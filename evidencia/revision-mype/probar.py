"""Decisión al día 1. Buen comparador y modelos reciben la misma información admisible."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parent
BANK = "CMAC TRUJILLO"
PEERS = ["CMAC PIURA", "CMAC PAITA", "CMAC DEL SANTA", "CMAC SULLANA"]
LIMIT = .75  # Puntos porcentuales de aumento desde el último día anterior al trimestre.
RULES = ["tendencia", "pares", "estacional", "micro_siempre", "pequena_siempre"]


def panel():
    raw = pd.read_csv(ROOT / "mora.csv")
    weather = pd.read_csv(ROOT / "clima.csv", index_col="fecha")
    weather.index = pd.PeriodIndex(weather.index, freq="M")
    raw["fecha"] = pd.PeriodIndex(raw.fecha, freq="M")
    banks = raw.pivot(index="fecha", columns=["segmento", "entidad"], values="mora_pct")
    assert banks.index.equals(pd.period_range(banks.index.min(), banks.index.max(), freq="M"))
    weather = weather.reindex(banks.index)
    climate = {f"{c}_m1": weather[c].shift(2) for c in weather}
    climate.update({f"{c}_m3": weather[c].rolling(3).mean().shift(2) for c in weather})
    climate = pd.DataFrame(climate)
    groups = []
    for segment in ["micro", "pequena"]:
        s = banks[segment][BANK]
        peer = banks[segment][PEERS]
        x = pd.DataFrame(index=banks.index)
        x["micro"] = int(segment == "micro")
        x["sin"] = np.sin(x.index.month * np.pi / 6)
        x["cos"] = np.cos(x.index.month * np.pi / 6)
        x["nivel"] = s.shift(2)
        x["pares_nivel"] = peer.median(axis=1).shift(2)
        for h in [1, 3, 6, 12]:
            x[f"propia_{h}"] = s.diff(h).shift(2)
            # Diferencia por entidad antes de calcular la mediana, también ante salidas de entidades.
            x[f"pares_{h}"] = peer.diff(h).median(axis=1).shift(2)
        x["estacional"] = (s.shift(10)-s.shift(13) + s.shift(22)-s.shift(25))/2
        x["tendencia"] = x.propia_3
        x["pares"] = .5*(x.pares_3+x.propia_3)
        x["micro_siempre"] = x.micro
        x["pequena_siempre"] = 1-x.micro
        x["base_real"] = s.shift(1)
        x["final_real"] = s.shift(-2)
        x["delta"] = x.final_real-x.base_real
        x["cruce_norma"] = (x.index-1 < pd.Period("2024-10",freq="M")) & (x.index+2 >= pd.Period("2024-10",freq="M"))
        x = x.join(climate)
        x["segmento"] = segment
        groups.append(x)
    data = pd.concat(groups).dropna().sort_index()
    data = data.loc[~data.cruce_norma]
    data = data.loc[:"2025-12"]
    assert data.groupby(level=0).size().eq(2).all()
    return data, list(climate)


def predict():
    data, climate = panel()
    finance = ["micro", "sin", "cos", "nivel", "pares_nivel", "estacional",
               *[c for c in data if c.startswith(("propia_", "pares_")) and c != "pares_nivel"]]
    outputs = []
    for year in range(2016, 2026):
        # Enero usa información hasta noviembre previo. Última etiqueta admisible: decisión de septiembre.
        train = data[data.index <= pd.Period(f"{year-1}-09", freq="M")]
        test = data[data.index.year == year].copy()
        for suffix, cols in [("fin", finance), ("clima", finance + climate)]:
            # El modelo lineal puede dar pesos climáticos y estacionales distintos a cada cartera.
            interaction = [c for c in cols if c != "micro"]
            def design(frame):
                terms = frame[interaction].mul(frame.micro, axis=0).add_prefix("micro_x_")
                return pd.concat([frame[cols], terms], axis=1)
            for penalty in [10, 100]:
                linear = make_pipeline(StandardScaler(), Ridge(alpha=penalty))
                linear.fit(design(train), train.delta)
                test[f"lineal_{suffix}_{penalty}"] = linear.predict(design(test))
            for leaves in [3, 7]:
                tree = HistGradientBoostingRegressor(max_leaf_nodes=leaves, min_samples_leaf=16,
                    max_iter=80, learning_rate=.05, l2_regularization=6, early_stopping=False, random_state=19)
                tree.fit(train[cols], train.delta)
                test[f"arbol_{suffix}_{leaves}"] = tree.predict(test[cols])
        outputs.append(test)
    return pd.concat(outputs)


def decisions(predictions):
    entries = []
    methods = RULES + [c for c in predictions if c.startswith(("lineal_", "arbol_"))]
    for date, frame in predictions.groupby(level=0):
        for method in methods:
            chosen = frame.sort_values([method, "segmento"], ascending=[False, True]).iloc[0]
            entries.append(dict(fecha=str(date), metodo=method, segmento=chosen.segmento,
                puntaje=chosen[method], mora_inicial=chosen.base_real, mora_final=chosen.final_real, delta=chosen.delta,
                acierto=int(chosen.delta >= LIMIT), disponible=int(frame.delta.max() >= LIMIT),
                mejor_relativo=int(chosen.delta == frame.delta.max())))
    return pd.DataFrame(entries)


def leaders(table):
    val = table[table.fecha < "2019"]
    groups = dict(regla=RULES, lineal_fin=["lineal_fin_10", "lineal_fin_100"],
        lineal_clima=["lineal_clima_10","lineal_clima_100"], arbol_fin=["arbol_fin_3","arbol_fin_7"],
        arbol_clima=["arbol_clima_3","arbol_clima_7"])
    selected = {}
    for group, options in groups.items():
        score = val[val.metodo.isin(options)].groupby("metodo").agg(
            aciertos=("acierto","sum"), mejor=("mejor_relativo","sum")).sort_values(
            ["aciertos","mejor","metodo"], ascending=[False,False,True])
        selected[group] = score.index[0]
    return selected


if __name__ == "__main__":
    with threadpool_limits(1):
        result = decisions(predict())
    selected = leaders(result)
    result.to_csv(ROOT/"decisiones.csv", index=False, float_format="%.8f")
    summaries = []
    for title, start, end in [("desarrollo","2016","2019"), ("prueba_1","2019","2023"),
                              ("prueba_2","2023","2026"), ("prueba_total","2019","2026")]:
        for group, method in selected.items():
            rows = result[(result.fecha >= start) & (result.fecha < end) & (result.metodo == method)]
            summaries.append(dict(periodo=title, familia=group, metodo=method, meses=len(rows),
                oportunidades=rows.disponible.sum(), aciertos=rows.acierto.sum(),
                mayor_deterioro=rows.mejor_relativo.sum()))
    summary = pd.DataFrame(summaries)
    summary.to_csv(ROOT/"resumen.csv", index=False)
    print(summary.to_string(index=False))
