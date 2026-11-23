"""Ensayo exploratorio de una política de oferta. Encuestas originales de BRAC.

Uso: python compras.py ruta/replication.zip carpeta_de_resultados
"""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd


KEYS = ["hchyid", "vo_id", "brac_id"]
FEATURES = ["negocio", "inundacion", "historial", "credito_multiple", "siembra"]
ARMS = ["modelo", "regla_negocio", "regla_inundacion"]


def read_file(archive, name):
    with archive.open(f"replication/data/{name}.csv") as source:
        return pd.read_csv(source, low_memory=False, na_values=["n/a"])


def prepare_branches(baseline, survey, year):
    survey = survey.copy()
    if year == 2016:
        survey = survey.rename(columns={"sur_area_distname": "district"})
        fields = [c for c in survey if c.startswith(("value_business_", "value_machinery_", "value_furni_",
                                                     "value_vehicle_", "value_land_", "value_other_asset_"))
                  and "_purchase" in c]
        amount = survey[fields].apply(pd.to_numeric, errors="coerce").sum(axis=1)
    else:
        amount = pd.to_numeric(survey.pur_asset_amount, errors="coerce").fillna(0)
    survey["compro"] = (amount > 0).astype(float)
    if year == 2017:
        survey = survey.loc[survey.new_branch_2017 == 0]
    linked = survey.merge(baseline[KEYS], on=KEYS, validate="one_to_one")
    group = linked.groupby("hchyid")
    assert group.treat_branch.nunique().max() == 1
    return group.agg(compro=("compro", "mean"), grupo=("treat_branch", "first"),
                     distrito=("district", "first"), personas=("compro", "size"))


def run(zip_path, output):
    with ZipFile(zip_path) as archive:
        baseline = read_file(archive, "baseline").rename(columns={"basicvo_id": "vo_id", "basicbrac_id": "brac_id"})
        baseline = baseline.loc[baseline.basictype_borrower.isin(["type1", "type1_back"])].copy()
        baseline["negocio"] = baseline.incomeincome_business.eq("yes")
        baseline["inundacion"] = baseline.floodingbeen_flooded.eq("yes")
        years = [f"flooded_{year}" for year in range(2010, 2016)]
        baseline["historial"] = baseline[years].astype("boolean").fillna(False).sum(axis=1) / len(years)
        baseline["credito_multiple"] = baseline.borrownum_bor_loans > 1
        land = ["land_aman_own", "land_aman_rent", "land_aman_share"]
        baseline["siembra"] = baseline[land].apply(pd.to_numeric, errors="coerce").sum(axis=1) > 0
        profiles = baseline.groupby("hchyid")[FEATURES].mean()
        first = prepare_branches(baseline, read_file(archive, "endline_1"), 2016).join(profiles)
        second = prepare_branches(baseline, read_file(archive, "endline_2"), 2017).join(profiles)
    # Misma partición fijada en la prueba previa de siembra. Separar por agencia y por campaña.
    def fold(index):
        return int(hashlib.sha256(f"Vigia-BRAC-2016-{index}".encode()).hexdigest()[:8], 16) % 2
    train = first.loc[first.index.map(fold) == 0]
    test = second.loc[second.index.map(fold) == 1].copy()
    assert set(train.index).isdisjoint(test.index)
    assert (first.loc[test.index, "grupo"] == test.grupo).all()
    mean, std = train[FEATURES].mean(), train[FEATURES].std().replace(0, 1)
    def design(frame):
        scaled = ((frame[FEATURES] - mean) / std).to_numpy(dtype=float)
        return np.column_stack([np.ones(len(frame)), scaled])
    predictions = []
    for arm in (0, 1):
        subgroup = train.loc[train.grupo == arm]
        x = design(subgroup)
        penalty = np.diag([0] + [10] * len(FEATURES))
        coefficient = np.linalg.solve(x.T @ x + penalty, x.T @ subgroup.compro)
        predictions.append(design(test) @ coefficient)
    m0, m1 = predictions
    test["modelo"] = m1 - m0
    # Alternativas transparentes disponibles antes del programa.
    test["regla_negocio"] = test.negocio * (1 + test.historial)
    test["regla_inundacion"] = test.historial + 0.000001 * test.negocio
    # Intención de ofrecer en 2016 y permanencia de la política, no efecto de disponer un préstamo.
    a = test.grupo
    test["efecto_ajustado"] = m1 - m0 + 2 * a * (test.compro - m1) - 2 * (1 - a) * (test.compro - m0)
    capacity = len(test) // 2
    for name in ARMS:
        selected = test.sort_values(name, ascending=False, kind="stable").index[:capacity]
        test["sel_" + name] = test.index.isin(selected).astype(int)
    rng = np.random.default_rng(21886)
    print(f"Entrenamiento {len(train)} agencias en 2016. Evaluación {len(test)} en 2017, "
          f"{test.personas.sum()} participantes enlazados, {capacity} plazas y {test.distrito.nunique()} distritos.")
    for rule in ARMS[1:]:
        contrast = (test.sel_modelo - test["sel_" + rule]) * test.efecto_ajustado
        districts = contrast.groupby(test.distrito).agg(["sum", "size"])
        sample = rng.integers(len(districts), size=(10000, len(districts)))
        sampled_sum = districts["sum"].to_numpy()[sample].sum(axis=1)
        sampled_n = districts["size"].to_numpy()[sample].sum(axis=1)
        interval = np.quantile(100 * len(test) * sampled_sum / (capacity * sampled_n), [.025, .975])
        common = (test.sel_modelo * test["sel_" + rule]).sum()
        print(f"{rule}: {common} comunes. Diferencia estimada {100 * contrast.sum()/capacity:.2f} pp, "
              f"intervalo exploratorio por distrito {interval.round(2)}.")
    output.mkdir(parents=True, exist_ok=True)
    test[["distrito", "personas", "compro", "grupo", "efecto_ajustado"] +
         ["sel_" + name for name in ARMS]].to_csv(output / "compras_por_agencia.csv")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("zip", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    run(args.zip, args.output)
