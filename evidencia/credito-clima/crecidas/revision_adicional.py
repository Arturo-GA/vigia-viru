"""Reproduce políticas complementarias de alertas diarias en Chicama."""
import pandas as pd
from threadpoolctl import threadpool_limits

from prueba import ROOT, decisions, forecast_scores, measure


WINDOWS = [
    ('calibración', '2014', '2017-12-28'),
    ('2018–2021', '2018', '2021-12-28'),
    ('2022–2025', '2022', '2025-12-28'),
]


def relax(scores, original, onset, target, lead):
    """Select a less restrictive threshold on calibration, allowing up to 12 false alerts."""
    scores = scores.loc['2014':'2017-12-28']
    onsets = set(onset.index[onset.eq(1)])
    # Every candidate includes at least one additional raw signal in calibration.
    thresholds = scores.unique()
    best = None
    for threshold in thresholds[thresholds < original]:
        alerts = decisions(scores.index, scores.values, threshold)
        hits = set()
        false = unknown = 0
        for date in alerts:
            if pd.isna(target.at[date]):
                unknown += 1
                continue
            matches = {date + pd.Timedelta(days=day) for day in [lead, lead+1]} & onsets
            hits.update(matches)
            false += not bool(matches)
        if false <= 12:
            # Allow the simple rule to use up to the same false-alarm allowance.
            key = (len(hits), len(alerts)-unknown, threshold)
            if best is None or key > best[0]:
                best = (key, threshold)
    return original if best is None else best[1]


def compare(df, primary, lag):
    lead = 2
    _, onset, target, scores = forecast_scores(df, lead, lag)
    thresholds = primary[(primary.ventana == 'calibración') & (primary.horizonte == lead) &
                         (primary.rezago == lag)].set_index('metodo').umbral_aviso
    base = scores['persistencia']
    relaxed = relax(base, thresholds['persistencia'], onset, target, lead)
    base_raw = base >= thresholds['persistencia']
    signals = {'persistencia': (base_raw, base_raw & False),
               'persistencia_flexible': (base_raw, base >= relaxed)}
    for method in ['boosting_dos_aforos', 'analogos_dos_aforos', 'lineal_dos_aforos', 'logistica_dos_aforos']:
        signals['persistencia+' + method] = (base_raw, scores[method] >= thresholds[method])

    totals = []
    history = []
    for label, start, end in WINDOWS:
        for name, (baseline, extra) in signals.items():
            signal = (baseline | extra).loc[start:end]
            emitted = decisions(signal.index, signal.values, 1)
            counts, events = measure(onset, target, signal.index, emitted, lead)
            totals.append(dict(ventana=label, rezago=lag, politica=name,
                               umbral_base=thresholds['persistencia'], umbral_flexible=relaxed, **counts))
            for date, status, event in events:
                day = pd.Timestamp(date)
                source = 'ambos' if baseline.at[day] and extra.at[day] else ('Salinar' if baseline.at[day] else 'adicional')
                history.append(dict(ventana=label, rezago=lag, politica=name, fecha_aviso=date,
                                    emisor=source, resultado=status, fecha_evento=event))
    return totals, history


if __name__ == '__main__':
    df = pd.read_csv(ROOT/'aforos.csv.gz', index_col='date', parse_dates=['date'])
    primary = pd.read_csv(ROOT/'resultados.csv')
    records, history = [], []
    with threadpool_limits(limits=1):
        for lag in [0, 1]:
            block, events = compare(df, primary, lag)
            records.extend(block)
            history.extend(events)
    summary = pd.DataFrame(records)
    summary.to_csv(ROOT/'revision_resultados.csv', index=False)
    pd.DataFrame(history).to_csv(ROOT/'revision_avisos.csv', index=False)
    print(summary.to_string(index=False))
