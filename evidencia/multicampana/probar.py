"""Tres cohortes MYPE del mismo trimestre peruano, con presupuesto exacto por día."""

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "comite-yaku"))
from comparar import CATEGORIES, NUMERIC, daily_choices, feasible_budget, features, load, reconstruct


def variables(frame):
    climate = pd.read_csv(ROOT / "revision-mype" / "clima.csv", index_col="fecha")
    climate["lluvia_norte"] = climate[["tumbes", "chira", "chancay", "jequetepeque", "chicama", "santa"]].mean(axis=1)
    previous = (frame.FechaOtorgamiento.dt.to_period("M") - 2).astype(str)
    # PlazoReal puede representar un plazo observado a posteriori.
    numeric = [name for name in NUMERIC if name != "plazo_log"]
    month = frame.FechaOtorgamiento.dt.month
    for fn in (np.sin, np.cos):
        frame[fn.__name__] = fn(2 * np.pi * month / 12)
        numeric.append(fn.__name__)
    weather = []
    for indicator in ["nino12", "nino34", "lluvia_norte"]:
        frame[indicator] = previous.map(climate[indicator])
        assert frame[indicator].notna().all()
        weather.append(indicator)
        for factor in ["monto_log", "ScoreOriginacionMicro"]:
            name = indicator + "_" + factor
            frame[name] = frame[indicator] * frame[factor]
            weather.append(name)
    return numeric, weather


def estimate(d, train, test, numeric, weather):
    score = "ScoreOriginacionMicro"
    direction = np.sign(d.loc[train, [score, "resultado"]].corr().iloc[0, 1])
    assert direction in [-1, 1]
    fields = ["FechaOtorgamiento", "centimos", "resultado", "mora_30", "mora_90", "mora_120"]
    out = d.loc[test, fields].copy()
    out["puntaje_origen"] = direction * d.loc[test, score].fillna(d.loc[train, score].median())
    # El mismo orden aleatorio para todos los empates, independiente de la mora.
    out["desempate"] = np.random.default_rng(127).permutation(len(out))
    for suffix, columns in [("fin", numeric), ("clima", numeric + weather)]:
        x = features(d, train, columns)
        prep = ColumnTransformer([
            ("num", make_pipeline(SimpleImputer(strategy="median", add_indicator=True), StandardScaler()), columns),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORIES)])
        models = {
            "analista": make_pipeline(prep, LogisticRegression(C=0.5, max_iter=500)),
            "arboles": HistGradientBoostingClassifier(
                max_iter=100, max_leaf_nodes=15, l2_regularization=10, min_samples_leaf=120,
                random_state=71, early_stopping=False, categorical_features="from_dtype")}
        for name, model in models.items():
            model.fit(x.loc[train], d.loc[train, "resultado"])
            out[f"{name}_{suffix}"] = model.predict_proba(x.loc[test])[:, 1]
    return out


def same_budget(day, limit):
    cap = feasible_budget(day.centimos, int(limit * 100))
    methods = ["puntaje_origen", "analista_fin", "analista_clima", "arboles_fin", "arboles_clima"]
    for method in methods:
        ordered = day.sort_values([method, "desempate"])
        for reserve in (min(cap // 10, 1_000_000), cap // 4, cap // 2, cap):
            choice = daily_choices(ordered, cap, reserve)
            if choice[-1][-1] >> (cap - choice[1]) & 1:
                break
        ids = reconstruct(choice, cap)
        chosen = day.loc[ids]
        assert chosen.centimos.sum() == cap
        values = {"colocado_cent": cap, "elegidos": len(chosen)}
        for threshold in (30, 90, 120):
            y = chosen[f"mora_{threshold}"]
            values[f"casos_{threshold}"] = int(y.eq(1).sum())
            values[f"principal_{threshold}_cent"] = int(chosen.loc[y.eq(1), "centimos"].sum())
            values[f"desconocidos_{threshold}"] = int(y.isna().sum())
            values[f"desconocido_{threshold}_cent"] = int(chosen.loc[y.isna(), "centimos"].sum())
        yield method, values


def main(source, dest):
    d = load(source, 90)
    d = d[d.SegmentoCartera.isin([1, 2]) & d.FechaOtorgamiento.between("2020-01-01", "2023-03-31")].copy()
    numeric, weather = variables(d)
    daily, cohorts = [], []
    for year in (2021, 2022, 2023):
        start = pd.Timestamp(year, 1, 1)
        # La observación de 180 días de cada ejemplo termina antes de la campaña.
        train = d.FechaOtorgamiento.lt(start - pd.Timedelta(days=180)) & d.resultado.notna()
        test = d.FechaOtorgamiento.between(start, pd.Timestamp(year, 3, 31))
        with threadpool_limits(limits=2):
            scored = estimate(d, train, test, numeric, weather)
        cohorts.append({"temporada": year, "entrenamiento": int(train.sum()), "moras_entrenamiento": int(d.loc[train, "resultado"].sum()),
                        "ultima_originacion_entrenamiento": d.loc[train, "FechaOtorgamiento"].max().date(),
                        "expedientes": int(test.sum()), "moras_90": int(d.loc[test, "resultado"].eq(1).sum()),
                        "desconocidos_90": int(d.loc[test, "resultado"].isna().sum()), "dias": scored.FechaOtorgamiento.nunique()})
        for limit in (200_000, 100_000, 400_000):
            for date, day in scored.groupby("FechaOtorgamiento"):
                for method, values in same_budget(day, limit):
                    daily.append({"temporada": year, "fecha": date.date(), "tope": limit, "metodo": method, **values})
            print(year, limit, "terminado", flush=True)
        pd.DataFrame(cohorts).to_csv(dest / "cohortes.csv", index=False)
        frame = pd.DataFrame(daily)
        totals = frame.drop(columns="fecha").groupby(["temporada", "tope", "metodo"], as_index=False).sum()
        assert totals.groupby(["temporada", "tope"]).colocado_cent.nunique().eq(1).all()
        totals.to_csv(dest / "resultados.csv", index=False)
        # Solo totales semanales: no divulgar expedientes ni puntajes individuales.
        frame["semana"] = pd.to_datetime(frame.pop("fecha")).dt.to_period("W-SUN").dt.start_time
        weekly = frame.groupby(["temporada", "tope", "metodo", "semana"], as_index=False).sum()
        weekly.to_csv(dest / "semanas.csv", index=False)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("archivo", type=Path)
    ap.add_argument("--salida", type=Path, default=Path(__file__).resolve().parent)
    args = ap.parse_args()
    main(args.archivo, args.salida)
