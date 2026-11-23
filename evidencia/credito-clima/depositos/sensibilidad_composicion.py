"""Agrega composición de depósitos al mismo ensayo en todas las provincias/fechas elegibles."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits

import prueba

ROOT = Path(__file__).resolve().parent
NOMBRES = ["participacion_plazo", "participacion_me"]
EXTENSION = NOMBRES + [f"variacion_12m_{nombre}" for nombre in NOMBRES]


def calcular_participaciones(archivo):
    insumos = pd.read_csv(archivo).rename(columns={"fecha": "date", "departamento": "dep", "provincia": "prov"})
    insumos = insumos[insumos.dep.isin(prueba.climate().dep.unique())].copy()
    total = insumos[["ahorro_mn", "ahorro_me", "plazo_mn", "plazo_me"]].sum(axis=1)
    insumos[NOMBRES[0]] = (insumos.plazo_mn + insumos.plazo_me) / total.where(total > 0)
    insumos[NOMBRES[1]] = (insumos.ahorro_me + insumos.plazo_me) / total.where(total > 0)
    insumos[prueba.KEY + NOMBRES].sort_values(prueba.KEY).to_csv(
        ROOT / "composicion.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})


def pasado(composicion, meses):
    anteriores = composicion.copy()
    anteriores["date"] = (pd.PeriodIndex(anteriores.date, freq="M") + meses).astype(str)
    return anteriores.rename(columns={c: c + f"_{meses}" for c in NOMBRES})


def ejecutar():
    # La extracción principal determina la muestra antes de agregar las variables.
    panel = prueba.features(pd.read_csv(ROOT / "saldos.csv.gz"))
    composicion = pd.read_csv(ROOT / "composicion.csv.gz")
    for desplazamiento in [2, 14]:
        panel = panel.merge(pasado(composicion, desplazamiento), on=prueba.KEY, how="left", validate="one_to_one")
    for c in NOMBRES:
        panel[c] = panel[c + "_2"]
        panel[f"variacion_12m_{c}"] = panel[c + "_2"] - panel[c + "_14"]
    if not np.isfinite(panel[EXTENSION].to_numpy()).all():
        raise ValueError("La sensibilidad debe utilizar la misma muestra, sin valores ausentes.")
    predictores_originales = prueba.BANK
    try:
        prueba.BANK = predictores_originales + EXTENSION
        pred = prueba.models(panel)
    finally:
        prueba.BANK = predictores_originales
    traza = []
    for fecha, candidatas in pred.groupby("date"):
        for modelo in ("banca", "banca_clima"):
            elegidas = candidatas.sort_values([modelo, "dep", "prov"], ascending=[False, True, True]).head(3)
            for i, row in enumerate(elegidas.itertuples(), 1):
                traza.append(dict(date=fecha, modelo=modelo, puesto=i, dep=row.dep, prov=row.prov, caida_miles=row.caida,
                                  cambio_neto_miles=row.cambio_neto, caida_universo_miles=candidatas.caida.sum(min_count=1),
                                  candidatas=len(candidatas), etiquetadas=candidatas.caida.notna().sum()))
    traza = pd.DataFrame(traza)
    traza.to_csv(ROOT / "decisiones_composicion.csv", index=False)
    mes = traza.groupby(["date", "modelo"]).agg(captura=("caida_miles", "sum"), total=("caida_universo_miles", "first")).reset_index()
    resumen = []
    ventanas = {"desarrollo": (2016, 2018), "prueba_1": (2019, 2022), "prueba_2": (2023, 2026)}
    for bloque, (primero, ultimo) in ventanas.items():
        dentro = mes.date.str[:4].astype(int).between(primero, ultimo)
        for modelo, filas in mes[dentro].groupby("modelo"):
            resumen.append(dict(bloque=bloque, modelo=modelo, meses=len(filas), captura_miles=filas.captura.sum(),
                                denominador_miles=filas.total.sum(), porcentaje=100*filas.captura.sum()/filas.total.sum()))
    resumen = pd.DataFrame(resumen)
    resumen.to_csv(ROOT / "resultados_composicion.csv", index=False)
    print(resumen.to_string(index=False))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--insumos", help="CSV opcional con las cuatro partidas SBS por provincia y mes")
    args = parser.parse_args()
    if args.insumos:
        calcular_participaciones(args.insumos)
    with threadpool_limits(limits=1):
        ejecutar()
