"""Controles de capacidad, materialidad, pandemia y comparación de saldos observados."""
from pathlib import Path
import numpy as np
import pandas as pd
from probar import leaders

ROOT = Path(__file__).resolve().parent
d = pd.read_csv(ROOT / "decisiones.csv")
methods = leaders(d)
dev = d[d.fecha < "2019"]
test = d[d.fecha >= "2019"].copy()
cash = pd.read_csv(ROOT / "saldos.csv")
cash["fecha"] = pd.PeriodIndex(cash.fecha, freq="M")
cash = cash.pivot(index="fecha", columns="segmento", values="atrasados_miles_soles")
cash_diff = cash.shift(-2) - cash.shift(1)
results, activation = [], []
for name, method in methods.items():
    full = test[test.metodo == method].copy()
    # Umbral fijo por familia. En desarrollo habría habilitado 1 de cada 4 revisiones mensuales.
    threshold = dev.loc[dev.metodo == method, "puntaje"].quantile(.75)
    go = full.puntaje >= threshold
    activation.append(dict(metodo=method, umbral=threshold, meses=len(full), activaciones=go.sum(),
        aciertos=full.loc[go,"acierto"].sum(), activaciones_sin_alza_material=(1-full.loc[go,"acierto"]).sum(),
        oportunidades=full.disponible.sum()))
    masks = {"total": np.ones(len(full),dtype=bool),
             "sin_2020_2021": ~full.fecha.str[:4].isin(["2020","2021"]),
             "2020_2021": full.fecha.str[:4].isin(["2020","2021"]),
             "desde_noviembre_2024": full.fecha >= "2024-11",
             "hasta_julio_2024": full.fecha <= "2024-07",
             "trimestres_sin_solapamiento": full.fecha.str[-2:].isin(["01","04","07","10"])}
    for label, mask in masks.items():
        sub = full.loc[mask]
        for cutoff in [.5,.75,1.0]:
            counts = (sub.delta >= cutoff).sum()
            results.append(dict(metodo=method, corte=label, materialidad_pp=cutoff, meses=len(sub),
                aciertos=counts))
pd.DataFrame(results).to_csv(ROOT/"sensibilidad.csv", index=False)
pd.DataFrame(activation).to_csv(ROOT/"activacion.csv", index=False)

rule = test[test.metodo==methods["regla"]].set_index("fecha")
tree = test[test.metodo==methods["arbol_clima"]].set_index("fecha")
diff = []
for date in rule.index:
    if rule.loc[date, "segmento"] == tree.loc[date, "segmento"]:
        continue
    period = pd.Period(date, freq="M")
    for k, row in [("regla", rule.loc[date]), ("arbol_clima", tree.loc[date])]:
        segment = row.segmento
        diff.append(dict(fecha=date, metodo=k, segmento=segment, tasa_inicial=row.mora_inicial,
            tasa_final=row.mora_final, aumento_pp=row.delta, acierto=row.acierto,
            atrasados_inicial_miles_soles=cash.loc[period-1,segment],
            atrasados_final_miles_soles=cash.loc[period+2,segment],
            cambio_atrasados_miles_soles=cash_diff.loc[period,segment]))
out = pd.DataFrame(diff)
out.to_csv(ROOT/"desacuerdos.csv", index=False, float_format="%.7f")
only = out.groupby("fecha").filter(lambda g: g.acierto.nunique() == 2)
print(only.to_string(index=False))
print(pd.DataFrame(activation).to_string(index=False))

# Objetivo económico distinto: localizar S/3 millones de incremento en el SALDO atrasado.
# C-1242 y C-1228 permiten aproximar el tamaño conocido de la cartera a t-2.
# Valor en miles de soles. Las diferencias entre cortes incluyen entradas, recuperos y castigos.
rates = pd.read_csv(ROOT / "mora.csv").query("entidad == 'CMAC TRUJILLO'")
rates["fecha"] = pd.PeriodIndex(rates.fecha, freq="M")
rates = rates.pivot(index="fecha",columns="segmento",values="mora_pct")
gross = 100*cash/rates
from probar import predict
from threadpoolctl import threadpool_limits
with threadpool_limits(1):
    forecasts = predict()
money = []
for date, group in forecasts.groupby(level=0):
    selected = {}
    for name, method in methods.items():
        score = group.set_index("segmento")[method] * gross.loc[date-2] / 100
        selected[name] = score.idxmax()
    selected["mayor_saldo_creditos"] = gross.loc[date-2].idxmax()
    selected["tendencia_atrasado_soles"] = (cash.loc[date-2]-cash.loc[date-5]).idxmax()
    selected["misma_temporada_soles"] = ((cash.loc[date-10]-cash.loc[date-13])
                                       + (cash.loc[date-22]-cash.loc[date-25])).idxmax()
    for name, segment in selected.items():
        outcome = cash_diff.loc[date,segment]
        money.append(dict(fecha=str(date),metodo=name,segmento=segment,cambio_miles_soles=outcome,
            acierto=int(outcome>=3000),disponible=int(cash_diff.loc[date].max()>=3000),
            mayor_incremento=int(outcome==cash_diff.loc[date].max())))
amt = pd.DataFrame(money)
amt.to_csv(ROOT/"contraste_soles.csv",index=False,float_format="%.6f")
print(amt[amt.fecha >= "2019"].groupby("metodo")[["acierto","disponible","mayor_incremento"]].sum().to_string())
