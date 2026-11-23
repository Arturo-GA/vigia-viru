"""Reproduce ocho predicciones sin descargar las bases completas."""
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def main():
    root = Path(__file__).resolve().parent
    panel = pd.read_csv(root/"panel.csv").set_index("year").sort_index()
    seasons = pd.read_csv(root/"temporadas.csv").set_index("year")
    observed = pd.read_csv(root/"caudales_historicos.csv").set_index("years").fma
    assert observed.index.min() == 1982 and observed.index.max() == 2017 and len(observed) == 36
    threshold = observed.quantile(.8)
    old = panel.loc[:2017]
    check = panel.loc[2018:2025].copy()
    assert np.allclose(check.caudal_fma, seasons[["feb","mar","apr"]].mean(axis=1,skipna=False),atol=1e-7)
    cols = ["nino12","nino34","cambio_nino12","lluvia_nd"]
    estimator = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(), LogisticRegression(C=.5,max_iter=1000))
    estimator.fit(old[cols],old.caudal_fma.gt(threshold))
    check["p_modelo"] = estimator.predict_proba(check[cols])[:,1]
    check["p_clima"] = old.caudal_fma.gt(threshold).mean()
    check["evento"] = check.caudal_fma.gt(threshold)
    readout = pd.read_csv(root/"predicciones.csv").set_index("year")
    assert np.allclose(check.p_modelo, readout.prob, atol=.000006)
    check["nino12_calido"] = check.nino12.ge(.5)
    check["calido_o_caudal"] = check.nino12_calido | (check.enero.gt(old.enero.quantile(.8)) & check.enero.gt(check.diciembre))
    print(f"Umbral físico {threshold:.4f} m3/s, {len(old)} temporadas de entrenamiento y {len(check)} de prueba.")
    for level in (.25,.5,.75):
        check[f"modelo_{level}"]=check.p_modelo.ge(level)
    for method in ("nino12_calido","calido_o_caudal","modelo_0.25","modelo_0.5","modelo_0.75"):
        choice, truth = check[method], check.evento
        print(method, "TP, FP, FN, TN:",(choice & truth).sum(),(choice & ~truth).sum(),
              (~choice & truth).sum(),(~choice & ~truth).sum())
    for method in ("p_modelo","p_clima"):
        print(method, "Brier:",np.square(check[method]-check.evento.astype(float)).mean())
    print(check[["caudal_fma","p_modelo","p_clima","evento"]].round(4))


if __name__=="__main__":
    main()
