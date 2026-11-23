"""Anticipación de condiciones del fondo en Constante. Datos horarios de Zenodo."""

import argparse
from hashlib import md5
from pathlib import Path

import numpy as np
import pandas as pd


OXYGEN = 24.4  # Saturación porcentual de referencia fisiológica.
HEAT = 25.0  # Umbral exploratorio (°C), no umbral universal de mortandad.
MD5 = "badca66f6e3611f255e5ea628a80bf02"


def six_hours(mask):
    return np.convolve(mask.astype(int), np.ones(6, dtype=int), mode="valid").max() == 6


def daily_panel(path):
    if md5(path.read_bytes()).hexdigest() != MD5:
        raise ValueError("El archivo difiere de la versión de Zenodo 17675676.")
    data = pd.read_excel(path).dropna(subset=["Hora_Lima"]).set_index("Hora_Lima")
    assert data.index.is_unique and data.Zona.eq("Constante").all()
    hours = data[["Temp_fond", "DO_sat"]].sort_index().asfreq("h")
    rows = []
    for t in hours.index[hours.index.hour == 8]:
        past = hours.loc[t - pd.Timedelta(hours=47):t].to_numpy()
        future = hours.loc[t + pd.Timedelta(hours=24):t + pd.Timedelta(hours=47)].to_numpy()
        if len(past) != 48 or len(future) != 24 or not np.isfinite(past).all() or not np.isfinite(future).all():
            continue
        temperature, oxygen = past.T
        recent_heat = np.mean(temperature[-24:] >= HEAT)
        recent_low = np.mean(oxygen[-24:] < OXYGEN)
        # Comparador 2: gravedad de la peor variable, con tendencia reciente acotada.
        temp_est = temperature[-6:].mean() + np.clip(temperature[-6:].mean() - temperature[-24:-18].mean(), -2, 2)
        oxy_est = oxygen[-6:].mean() + np.clip(oxygen[-6:].mean() - oxygen[-24:-18].mean(), -10, 10)
        trend = max((temp_est - HEAT) / 2, (OXYGEN - oxy_est) / 10)
        row = {"fecha": t, "objetivo": int(six_hours(future[:, 0] >= HEAT) or six_hours(future[:, 1] < OXYGEN)),
               "ya_observada": int(six_hours(temperature[-24:] >= HEAT) or six_hours(oxygen[-24:] < OXYGEN)),
               "persistencia": max(recent_heat, recent_low), "tendencia": trend}
        for name, values in (("temperatura", temperature), ("oxigeno", oxygen)):
            for n in (6, 24, 48):
                row[f"{name}_{n}h"] = values[-n:].mean()
            row[f"{name}_extremo"] = values[-24:].max() if name == "temperatura" else values[-24:].min()
        rows.append(row)
    return pd.DataFrame(rows).set_index("fecha")


def logistic(train, test):
    cols = [s for s in train.columns if s not in ("objetivo", "ya_observada")]
    scale = train[cols].std().replace(0, 1)
    def inputs(frame):
        z = ((frame[cols] - train[cols].mean()) / scale).to_numpy()
        return np.column_stack([np.ones(len(z)), z])
    x = inputs(train)
    y = train.objetivo.to_numpy()
    weights = np.zeros(x.shape[1])
    ridge = np.diag([0] + [1] * (len(weights) - 1))
    for _ in range(50):
        p = 1 / (1 + np.exp(-np.clip(x @ weights, -35, 35)))
        information = x.T @ (x * (p * (1 - p))[:, None]) + ridge
        step = np.linalg.solve(information, x.T @ (p - y) + ridge @ weights)
        weights -= step
        if np.max(np.abs(step)) < 1e-7:
            break
    return inputs(test) @ weights


def complete_weeks(frame):
    weekdays = frame[frame.index.weekday < 5]
    return [week for _, week in weekdays.groupby(weekdays.index.to_period("W-SUN")) if len(week) == 5]


def book(week, method, threshold):
    # Se decide secuencialmente. El viernes consume el cupo si sigue disponible.
    for i in range(4):
        if week[method].iloc[i] >= threshold:
            return week.index[i]
    return week.index[4]


def run(path, first_test_year):
    panel = daily_panel(path)
    cutoff = pd.Timestamp(first_test_year, 1, 1)
    train = panel[panel.index + pd.Timedelta(hours=47) < cutoff].copy()
    test = panel[panel.index >= cutoff].copy()
    fitted_train, fitted_test = logistic(train, train), logistic(train, test)
    train["modelo"], test["modelo"] = fitted_train, fitted_test
    training_weeks = complete_weeks(train)
    test_weeks = complete_weeks(test)
    methods = ["persistencia", "tendencia", "modelo"]
    # Igual oportunidad de ajustar cuándo gastar la única visita semanal.
    quantiles = (0.50, 0.65, 0.80, 0.90, 0.95)
    thresholds = {}
    scores = {}
    for method in methods:
        candidates = train[method].quantile(quantiles).tolist()
        hits = [sum(int(w.at[book(w, method, c), "objetivo"]) for w in training_weeks) for c in candidates]
        best = int(np.argmax(hits))
        thresholds[method], scores[method] = candidates[best], hits[best]
    best_rule = max(methods[:2], key=scores.get)
    print(f"Días elegibles: entrenamiento {len(train)}, prueba {len(test)}. Semanas completas: {len(training_weeks)} y {len(test_weeks)}.")
    print(f"Aciertos de entrenamiento {scores}. Regla elegida: {best_rule}.")
    audit = []
    for week in test_weeks:
        row = {"lunes": week.index[0].date(), "dias_con_senal": int(week.objetivo.sum())}
        for method in methods:
            day = book(week, method, thresholds[method])
            row[method + "_fecha"] = day.date()
            row[method] = int(week.at[day, "objetivo"])
            row[method + "_sin_senal_previa"] = int(row[method] and not week.at[day, "ya_observada"])
        audit.append(row)
    result = pd.DataFrame(audit)
    print(result.groupby(pd.to_datetime(result.lunes).dt.year)[methods].agg(["sum", "count"]).to_string())
    print("Aciertos:", result[methods].sum().to_dict())
    print("Semanas solo modelo / solo regla:", int(((result.modelo == 1) & (result[best_rule] == 0)).sum()),
          int(((result.modelo == 0) & (result[best_rule] == 1)).sum()))
    print("Semanas con 0 o 5 días de señal:", int(result.dias_con_senal.isin([0, 5]).sum()))
    print("Aciertos sin señal en las 24 horas previas:",
          {m: int(result[m + "_sin_senal_previa"].sum()) for m in methods})
    print("Sensibilidad. Umbral fijado con los días de entrenamiento; aciertos de prueba:")
    for q in quantiles:
        print(q, {m: sum(int(w.at[book(w, m, train[m].quantile(q)), "objetivo"]) for w in test_weeks) for m in methods})
    print("Visita fija de lunes a viernes:", [sum(int(w.objetivo.iloc[i]) for w in test_weeks) for i in range(5)])
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path)
    parser.add_argument("--primer-anio-prueba", type=int, choices=(2017, 2018), default=2017)
    parser.add_argument("--detalle", type=Path, help="Guardar las decisiones semanales.")
    args = parser.parse_args()
    results = run(args.archivo, args.primer_anio_prueba)
    if args.detalle:
        results.to_csv(args.detalle, index=False)
