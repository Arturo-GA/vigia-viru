"""Ensayo histórico de una inspección por trimestre ante riesgo de caudal bajo."""
import argparse
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

OUT = Path(__file__).resolve().parent
TMP = OUT.parent
STATIONS = {"Tumbes": "PE_4724A3F6", "Chira": "PE_47E9177A", "Chancay-Lambayeque": "PE_200907",
            "Jequetepeque": "PE_201204", "Chicama": "PE_211001", "Santa": "PE_211408"}
HYDRO = ["q1", "q3", "q6", "p1", "p3", "p6", "n12", "n34"]
RULES = ["estacion", "persistencia", "indices", "analogos"]
MODELS = ["logistica", "arboles"]
ALL = RULES + MODELS


def features():
    sst = pd.read_csv(TMP / "prueba_clima/sst.txt", sep=r"\s+").iloc[:, [0, 1, 3, 9]].copy()
    sst.columns = ["year", "month", "n12", "n34"]
    sst.index = pd.to_datetime(sst[["year", "month"]].assign(day=1))
    frames = []
    with ZipFile(TMP / "CAMELS-PE_v1.0.1.zip") as archive:
        for name, gauge in STATIONS.items():
            with archive.open(f"CAMELS-PE/03_timeseries/by_catchment/{gauge}.csv") as fh:
                raw = pd.read_csv(fh, usecols=["date", "flow_obs", "prec"], parse_dates=["date"]).set_index("date")
            raw = raw.where(raw >= 0).asfreq("D")
            monthly = raw.resample("MS").mean()
            cover = raw.resample("MS").count().div(monthly.index.days_in_month, axis=0)
            monthly = monthly.where(cover >= .85).rename(columns={"flow_obs": "q", "prec": "p"})
            fr = pd.DataFrame(index=monthly.index)
            for field in ["q", "p"]:
                ranks = pd.Series(np.nan, index=fr.index)
                thresholds = ranks.copy()
                for month in range(1, 13):
                    ref = monthly.loc["1981":"1995", field]
                    ref = np.sort(ref.loc[ref.index.month == month].dropna().values)
                    if len(ref) < 8:
                        continue
                    v = monthly.loc[monthly.index.month == month, field].dropna()
                    ranks.loc[v.index] = (np.searchsorted(ref, v, side="left") + .5) / (len(ref) + 1.)
                    thresholds.loc[monthly.index.month == month] = np.quantile(ref, .20)
                fr[field+"1"] = ranks.shift(2)
                fr[field+"3"] = ranks.rolling(3, min_periods=2).mean().shift(2)
                fr[field+"6"] = ranks.rolling(6, min_periods=4).mean().shift(2)
                if field == "q":
                    future = pd.concat([monthly.q.shift(-i).div(thresholds.shift(-i)) for i in [1, 2]], axis=1)
                    fr["ratio1"], fr["ratio2"] = future.iloc[:, 0], future.iloc[:, 1]
                    fr["hit"] = future.lt(1).all(axis=1).astype(float).where(future.notna().all(axis=1))
                    fr["severity"] = (1-future).mean(axis=1).clip(lower=0).where(fr.hit == 1, 0.).where(fr.hit.notna())
            fr = fr.join(sst[["n12", "n34"]].shift(2))
            fr["month"], fr["year"] = fr.index.month, fr.index.year
            fr["seno"] = np.sin(fr.month * 2*np.pi/12)
            fr["coseno"] = np.cos(fr.month * 2*np.pi/12)
            fr["cuenca"] = name
            fr.index.name = "fecha"
            frames.append(fr.loc["1996":"2025"].reset_index().dropna(subset=HYDRO))
    return pd.concat(frames, ignore_index=True)


def predictions(frame):
    x = pd.concat([frame[HYDRO + ["seno", "coseno"]], pd.get_dummies(frame.cuenca, dtype=float)], axis=1)
    outputs = []
    for year in range(2006, 2026):
        # Inclusive September t-1 -> targets through November t-1, available by Jan 1.
        train = frame.loc[(frame.fecha <= pd.Timestamp(year-1, 9, 1)) & frame.hit.notna()]
        test = frame.loc[(frame.year == year) & frame.month.isin([3, 6, 9, 12])].copy()
        for method, model in [
            ("logistica", make_pipeline(StandardScaler(), LogisticRegression(C=.3, max_iter=500))),
            ("arboles", HistGradientBoostingClassifier(max_iter=75, max_leaf_nodes=5, min_samples_leaf=35,
                 learning_rate=.06, l2_regularization=4, early_stopping=False, random_state=123))]:
            model.fit(x.loc[train.index], train.hit)
            test[method] = model.predict_proba(x.loc[test.index])[:, 1]
        test["persistencia"] = 1 - test.q1
        test["indices"] = 1 - (.5*test.q1 + .3*test.q3 + .2*test.p3)
        std = train[HYDRO].std().clip(lower=.01)
        for idx, row in test.iterrows():
            offset = abs(train.month-row.month)
            historical = train[(train.cuenca == row.cuenca) & (np.minimum(offset, 12-offset)<=2)].copy()
            seasonal = historical[np.minimum(offset[historical.index], 12-offset[historical.index]) <= 1]
            test.loc[idx, "estacion"] = (seasonal.hit.sum()+1)/(len(seasonal)+2)
            deltas = historical[HYDRO].sub(row[HYDRO].astype(float)).div(std)
            nearest = historical.loc[deltas.pow(2).mean(axis=1).sort_values(kind="stable").head(12).index]
            test.loc[idx, "analogos"] = nearest.hit.mean()
        outputs.append(test)
    return pd.concat(outputs)


def decisions(pred):
    out = []
    for date, group in pred.groupby("fecha"):
        valid = (len(group) >= 3) and group.hit.notna().all()
        for name in ALL:
            row = group.sort_values([name, "cuenca"], ascending=[False, True]).iloc[0]
            out.append(dict(fecha=date, anio=date.year, metodo=name, cuenca=row.cuenca, acierto=row.hit,
                            deficit=row.severity, ratio1=row.ratio1, ratio2=row.ratio2, evaluable=valid,
                            candidatos=len(group), eventos=group.hit.sum(min_count=len(group)), prob=row[name]))
    output = pd.DataFrame(out)
    output["bloque"] = pd.cut(output.anio, [2005, 2013, 2019, 2025], labels=["desarrollo", "prueba1", "prueba2"])
    return output


def evaluate(reusar_panel=False):
    # float_precision=round_trip preserva empates del panel original al volver a ejecutar.
    if reusar_panel:
        frame = pd.read_csv(OUT / "panel_mensual.csv", parse_dates=["fecha"], float_precision="round_trip")
    else:
        frame = features()
        frame.to_csv(OUT / "panel_mensual.csv", index=False)
    with threadpool_limits(1):
        pred = predictions(frame)
    choices = decisions(pred)
    pred.to_csv(OUT / "cuencas.csv", index=False, float_format="%.6f")
    choices.to_csv(OUT / "decisiones.csv", index=False, float_format="%.6f")
    good = choices[choices.evaluable]
    summary = good.groupby(["metodo", "bloque"], observed=True).agg(aciertos=("acierto", "sum"), turnos=("fecha", "count"),
                         deficit=("deficit", "sum"), posibles=("eventos", lambda e: sum(e > 0))).reset_index()
    print(summary.to_string(index=False))
    dev = summary[summary.bloque == "desarrollo"].sort_values(["aciertos", "deficit", "metodo"], ascending=[False,False,True])
    base = dev[dev.metodo.isin(RULES)].iloc[0].metodo
    model = dev[dev.metodo.isin(MODELS)].iloc[0].metodo
    compare = good[good.metodo == base].merge(good[good.metodo == model], on="fecha", suffixes=("_regla","_modelo")).query("anio_regla >= 2014")
    compare["delta"] = compare.acierto_modelo-compare.acierto_regla
    annual = compare.groupby("anio_regla").delta.sum().values
    rng = np.random.default_rng(962)
    intervals = np.quantile(rng.choice(annual, (10000, len(annual)), replace=True).sum(axis=1), [.025,.975])
    print("elegidos", base, model, "pares", compare.delta.value_counts().to_dict(), "IC exploratorio", intervals)
    print(compare.loc[compare.delta != 0, ["fecha", "cuenca_regla", "acierto_regla", "cuenca_modelo", "acierto_modelo"]].to_string(index=False))
    print("2024", choices[(choices.anio == 2024) & choices.metodo.isin([base,model])].to_string(index=False))
    print("Cobertura", choices[choices.metodo == base].groupby(["bloque","candidatos","evaluable"], observed=True).size().to_string())
    summary.to_csv(OUT / "resultados.csv", index=False)
    for label, restricted in [("seis", good[good.candidatos == 6]), ("tres_o_mas", good)]:
        scores = restricted.groupby(["bloque", "metodo"], observed=True).acierto.agg(["count", "sum"])
        scores.to_csv(OUT / f"resultados_{label}.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--panel", action="store_true", help="Utilizar el panel calculado en vez del ZIP y el TXT")
    evaluate(parser.parse_args().panel)
