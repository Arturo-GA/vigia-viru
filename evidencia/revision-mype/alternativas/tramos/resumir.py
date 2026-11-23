"""Agregaciones verificables de las diez selecciones mensuales."""
import argparse
from pathlib import Path

import pandas as pd

from evaluar import read_records


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("provias", type=Path)
    parser.add_argument("salida", type=Path)
    args = parser.parse_args()
    raw = read_records(args.provias)
    forecasts = pd.read_csv(args.salida / "selecciones.csv.gz",parse_dates=["fecha"])
    forecasts = forecasts[forecasts.fecha >= pd.Timestamp(2024,1,1)].copy()
    counter = pd.read_csv(args.salida/"cobertura.csv",parse_dates=["fecha"])
    summary, sensitivity, different = [], [], []
    for (area,outcome), group in forecasts.groupby(["universo","destino"]):
        choices = group[group.principal].metodo.unique()
        model = next(s for s in choices if s in ("logistica","arboles"))
        rule = next(s for s in choices if s != model)
        cases = group[group.metodo.eq(model) & group.puesto.eq(1)]
        for year, short in group.groupby(group.fecha.dt.year):
            multi = short.groupby("metodo").acierto.sum()
            eligible = cases[cases.fecha.dt.year.eq(year)]
            total = counter[counter.fecha.dt.year.eq(year)]["total_"+outcome].sum() if area=="registro" else None
            summary.append(dict(ambito=area,objetivo=outcome,anio=year,vigilancias=10*len(eligible),
                sectores_mes_elegibles=int(eligible.disponibles.sum()), positivos_elegibles=int(eligible.positivos.sum()),
                todos_positivos_registro=total,modelo=model,aciertos_modelo=int(multi[model]),regla=rule,aciertos_regla=int(multi[rule])))
        for size in [3,5,10]:
            pick = group[group.puesto.le(size)]
            monthly = pick.groupby(["fecha","metodo"]).acierto.sum().unstack()
            delta = monthly[model] - monthly[rule]
            sensitivity.append(dict(ambito=area,objetivo=outcome,k=size,modelo=int(monthly[model].sum()),
                regla=int(monthly[rule].sum()),meses_gana_modelo=int((delta>0).sum()),
                meses_empatan=int((delta==0).sum()),meses_gana_regla=int((delta<0).sum())))
        tagged = group[group.principal & group.acierto.eq(1)]
        rows = tagged.groupby(["fecha","ruta","km_desde"]).filter(lambda g: len(g)==1)
        for r in rows.itertuples():
            after = raw[raw.fecha.between(r.fecha, r.fecha+pd.offsets.MonthEnd()) & raw.ruta.eq(r.ruta)
                        & raw.sector.eq(r.km_desde//5) & raw[outcome]]
            evt = after.sort_values(["fecha","id"]).iloc[0]
            different.append(dict(ambito=area,objetivo=outcome,mes_decision=r.fecha.date(),ruta=r.ruta,
                km_desde=r.km_desde,solo=r.metodo,puesto=r.puesto,provincia=evt.provincia,
                fecha_registrada=evt.fecha.date(),tipo=evt.tipo,id=int(evt.id)))
    pd.DataFrame(summary).to_csv(args.salida/"resumen.csv",index=False)
    pd.DataFrame(sensitivity).to_csv(args.salida/"sensibilidad.csv",index=False)
    pd.DataFrame(different).to_csv(args.salida/"desacuerdos.csv",index=False)


if __name__=="__main__":
    main()
