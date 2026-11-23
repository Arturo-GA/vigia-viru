"""Colocaciones históricas a igual presupuesto por día, segmento y monto exacto."""

import argparse
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from threadpoolctl import threadpool_limits


NUMERIC = ["ScoreOriginacionMicro", "Score_Sobreendeudamiento", "monto_log",
           "plazo_log", "TasaEfectiva"]
CATEGORIES = ["SegmentoCartera", "IdOficinaDesembolso", "CodigoProductoEspecifico"]


def load(path, late_days):
    basic = {"FechaOtorgamiento", "FechaCancelacion", "Monto", "ApoyoGobierno", "PlazoReal",
             *NUMERIC, *CATEGORIES}
    with ZipFile(path) as archive, archive.open("Data011.rpt") as stream:
        d = pd.read_csv(stream, sep=";", na_values="NULL", low_memory=False,
                        usecols=lambda c: c in basic or c.startswith("DiasVencido_") and c.endswith("FM"))
    for c in ["FechaOtorgamiento", "FechaCancelacion"]:
        d[c] = pd.to_datetime(d[c], errors="coerce", format="mixed").dt.normalize()
    d = d[d.ApoyoGobierno.eq(0) & d.Monto.gt(0)].copy()
    d["monto_log"] = np.log1p(d.Monto)
    d["plazo_log"] = np.log1p(d.PlazoReal.clip(lower=0))
    d["centimos"] = (d.Monto * 100).round().astype("int64")
    # Desenlace observable en los cierres dentro de los primeros 180 días.
    # No asumir que un saldo está pagado cuando faltan observaciones relevantes.
    cuts = (30, 90, 120)
    bad = {cut: pd.Series(False, index=d.index) for cut in cuts}
    missing = {cut: pd.Series(False, index=d.index) for cut in cuts}
    for c in d.filter(regex=r"^DiasVencido_\d{6}FM$"):
        date = pd.Timestamp(c.split("_")[1][:6] + "01") + pd.offsets.MonthEnd()
        age = (date - d.FechaOtorgamiento).dt.days
        alive = d.FechaCancelacion.isna() | d.FechaCancelacion.ge(date)
        valid = d[c].ge(0) & d[c].le(age)
        for cut in cuts:
            relevant = age.between(cut + 1, 180) & alive
            bad[cut] |= relevant & valid & d[c].gt(cut)
            missing[cut] |= relevant & ~valid
    for cut in cuts:
        d[f"mora_{cut}"] = np.where(bad[cut], 1.0, np.where(missing[cut], np.nan, 0.0))
    d["resultado"] = d[f"mora_{late_days}"]
    # No se utiliza el saldo estático, la cancelación ni atrasos futuros como predictores.
    return d


def features(d, train, numeric, max_categories=60):
    x = d[numeric + CATEGORIES].copy()
    for c in CATEGORIES:
        levels = x.loc[train, c].value_counts().head(max_categories).index.tolist()
        x[c] = pd.Categorical(x[c].map({v: str(v) for v in levels}).fillna("otro"),
                              categories=[str(v) for v in levels] + ["otro"])
    return x


def predictions(d, use_climate):
    train = d.FechaOtorgamiento.between("2020-01-01", "2021-12-31") & d.resultado.notna()
    numeric = list(NUMERIC)
    if use_climate:
        climate = pd.read_csv(Path(__file__).resolve().parents[1] / "revision-mype" / "clima.csv").set_index("fecha")
        climate["lluvia_norte"] = climate[["tumbes", "chira", "chancay", "jequetepeque", "chicama", "santa"]].mean(axis=1)
        # Dos meses de margen para evitar emplear registros del mes de la solicitud.
        previous = (d.FechaOtorgamiento.dt.to_period("M") - 2).astype(str)
        for name in ["nino12", "nino34", "lluvia_norte"]:
            d[name] = previous.map(climate[name])
            numeric.append(name)
            for predictor in ["monto_log", "ScoreOriginacionMicro"]:
                interaction = f"{name}_{predictor}"
                d[interaction] = d[name] * d[predictor]
                numeric.append(interaction)
    x = features(d, train, numeric)
    prep = ColumnTransformer([
        ("numericas", make_pipeline(SimpleImputer(strategy="median", add_indicator=True),
                                    StandardScaler()), numeric),
        ("categorias", OneHotEncoder(handle_unknown="ignore"), CATEGORIES)])
    conventional = make_pipeline(prep, LogisticRegression(C=0.5, max_iter=350))
    model = HistGradientBoostingClassifier(max_iter=100, max_leaf_nodes=15, l2_regularization=10,
                                           min_samples_leaf=120, random_state=71, early_stopping=False,
                                           categorical_features="from_dtype")
    valid_dates = d.FechaOtorgamiento.between("2022-07-01", "2022-08-31")
    test_dates = d.FechaOtorgamiento.between("2023-03-08", "2023-03-31")
    idx = d.index[valid_dates | test_dates]
    out = d.loc[idx, ["FechaOtorgamiento", "SegmentoCartera", "centimos", "resultado",
                      "mora_30", "mora_90", "mora_120"]].copy()
    with threadpool_limits(limits=2):
        for name, estimator in [("scorecard", conventional), ("arboles", model)]:
            estimator.fit(x.loc[train], d.loc[train, "resultado"])
            out[name] = estimator.predict_proba(x.loc[idx])[:, 1]
    # El sentido de la escala se determina únicamente en entrenamiento.
    s = d.loc[train, ["ScoreOriginacionMicro", "resultado"]].corr().iloc[0, 1]
    out["puntaje_banco"] = np.sign(s) * d.loc[idx, "ScoreOriginacionMicro"].fillna(
        d.loc[train, "ScoreOriginacionMicro"].median())
    out["desempate"] = np.random.default_rng(71).permutation(len(out))
    print("Operaciones de entrenamiento con resultado observable:", int(train.sum()))
    return out


def compare(frame):
    groups = ["FechaOtorgamiento", "SegmentoCartera", "centimos"]
    # Se conoce el conjunto del día al cierre. Nunca se filtra por el resultado.
    valid = frame.groupby(groups, dropna=False).centimos.transform("size") >= 2
    d = frame[valid].copy()
    cost = None
    metrics = {}
    for method in ("puntaje_banco", "scorecard", "arboles"):
        ordered = d.sort_values([method, "desempate"])
        g = ordered.groupby(groups, dropna=False)
        selected = ordered.index[g.cumcount() < g.centimos.transform("size") // 2]
        d[method] = d.index.isin(selected)
        rows = d.loc[selected]
        money = int(rows.centimos.sum())
        assert cost is None or cost == money
        cost = money
        bad = rows.resultado.eq(1)
        unknown = rows.resultado.isna()
        metrics[method] = {"operaciones": len(rows), "presupuesto": money / 100,
                           "casos_graves": int(bad.sum()), "principal_asociado": rows.loc[bad, "centimos"].sum() / 100,
                           "desconocidos": int(unknown.sum()), "principal_sin_desenlace": rows.loc[unknown, "centimos"].sum() / 100}
    return d, pd.DataFrame(metrics).T


def daily_choices(ordered, limit, reserve):
    # Mantiene el inicio de la lista. Con el resto busca subconjuntos de expedientes
    # enteros para cerrar el presupuesto hasta el céntimo, sin alterar los montos.
    money = ordered.centimos.to_numpy()
    if money.sum() <= limit:
        return 0, int(money.sum()), ordered.index.to_list(), [], [1]
    first = int(np.searchsorted(money.cumsum(), max(0, limit - reserve), side="right"))
    base = int(money[:first].sum())
    rest = limit - base
    mask = (1 << (rest + 1)) - 1
    reachable = [1]
    candidates = []
    for idx, amount in ordered.iloc[first:].centimos.items():
        if amount > rest:
            continue
        current = reachable[-1] | ((reachable[-1] << int(amount)) & mask)
        if current != reachable[-1]:
            reachable.append(current)
            candidates.append((idx, int(amount)))
        if current >> rest:
            break
    return rest, base, ordered.index[:first].to_list(), candidates, reachable


def reconstruct(choice, target):
    _, base, prefix, candidates, reachable = choice
    rem = target - base
    ids = list(prefix)
    for i in range(len(candidates) - 1, -1, -1):
        if (reachable[i] >> rem) & 1:
            continue
        idx, amount = candidates[i]
        ids.append(idx)
        rem -= amount
    assert rem == 0
    return ids


def feasible_budget(amounts, cap):
    total = int(amounts.sum())
    if total <= cap:
        return total
    # Un mismo límite monetario para cualquier política, calculado sin sus puntajes.
    mask = (1 << (cap + 1)) - 1
    reachable = 1
    for amount in amounts:
        if amount <= cap:
            reachable |= (reachable << int(amount)) & mask
        if reachable >> cap:
            return cap
    return reachable.bit_length() - 1


def fixed_budget(cohort, soles):
    methods = ("puntaje_banco", "scorecard", "arboles")
    if "scorecard_sin_clima" in cohort:
        methods += ("scorecard_sin_clima", "arboles_sin_clima")
    portfolios = {m: [] for m in methods}
    for _, day in cohort.groupby("FechaOtorgamiento"):
        target = feasible_budget(day.centimos, soles * 100)
        for method in methods:
            book = day.sort_values([method, "desempate"])
            for reserve in (min(target // 10, 1_000_000), target // 4, target // 2, target):
                choice = daily_choices(book, target, reserve)
                if (choice[-1][-1] >> (target - choice[1])) & 1:
                    break
            ids = reconstruct(choice, target)
            assert int(day.loc[ids, "centimos"].sum()) == target
            portfolios[method].extend(ids)
    rows = {}
    for method, ids in portfolios.items():
        f = cohort.loc[ids]
        rows[method] = [len(f), f.centimos.sum() / 100, int(f.resultado.eq(1).sum()),
                        f.loc[f.resultado.eq(1), "centimos"].sum() / 100,
                        int(f.resultado.isna().sum()), f.loc[f.resultado.isna(), "centimos"].sum() / 100]
    report = pd.DataFrame.from_dict(rows, orient="index",
        columns=["operaciones", "presupuesto", "casos_graves", "principal_asociado", "desconocidos", "principal_sin_desenlace"])
    for cut in (30, 90, 120):
        for method, ids in portfolios.items():
            f = cohort.loc[ids]
            report.at[method, f"principal_mora_{cut}"] = f.loc[f[f"mora_{cut}"].eq(1), "centimos"].sum() / 100
            report.at[method, f"sin_desenlace_{cut}"] = f[f"mora_{cut}"].isna().sum()
    return report


def main(path, output, only_mype, late_days, use_climate):
    loans = load(path, late_days)
    if only_mype:
        loans = loans[loans.SegmentoCartera.isin([1, 2])]
    d = predictions(loans, use_climate)
    if use_climate:
        finance = predictions(loans, False)
        assert d.index.equals(finance.index) and d.desempate.equals(finance.desempate)
        for name in ["scorecard", "arboles"]:
            d[name + "_sin_clima"] = finance[name]
    _, val = compare(d[d.FechaOtorgamiento.dt.year == 2022])
    options = val.loc[["scorecard", "puntaje_banco"]]
    comparator = (options.principal_asociado + options.principal_sin_desenlace).idxmin()
    cohort = d[d.FechaOtorgamiento.dt.year == 2023]
    print("Mora registrada en la cohorte completa:", int(cohort.resultado.eq(1).sum()),
          "expedientes sin desenlace:", int(cohort.resultado.isna().sum()))
    selected, test = compare(cohort)
    print("Validación previa:\n", val.to_string(), "\nReferencia elegida:", comparator)
    print("Cohorte de prueba / comparables:", len(cohort), len(selected))
    print(test.to_string())
    difference = selected[comparator].astype(int) - selected.arboles.astype(int)
    loss = selected.centimos * selected.resultado.fillna(0)
    delta = (difference * loss).sum() / 100
    missing = selected.resultado.isna()
    lower = delta - selected.loc[missing & difference.eq(-1), "centimos"].sum() / 100
    upper = delta + selected.loc[missing & difference.eq(1), "centimos"].sum() / 100
    print("Exposición nominal grave referencia menos IA; intervalo por registros incompletos:", delta, lower, upper)
    print("Selecciones exclusivas por política:", int(difference.eq(1).sum()))
    totals = {"validacion_pares": val, "marzo2023_pares": test}
    for amount in (100_000, 200_000, 400_000):
        batch = fixed_budget(cohort, amount)
        print(f"Tope diario {amount}:\n", batch.to_string())
        totals[f"marzo2023_tope_{amount}"] = batch
    if output:
        pd.concat(totals, names=["corte", "politica"]).to_csv(output)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("data011_zip", type=Path)
    ap.add_argument("--resumen", type=Path)
    ap.add_argument("--solo-mype", action="store_true")
    ap.add_argument("--dias", type=int, choices=(30, 90, 120), default=120)
    ap.add_argument("--con-clima", action="store_true")
    args = ap.parse_args()
    main(args.data011_zip, args.resumen, args.solo_mype, args.dias, args.con_clima)
