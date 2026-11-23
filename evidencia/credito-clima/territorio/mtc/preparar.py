"""Regenera variables de decisión antes de leer reportes de otras redes viales."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
KEY = ['dep', 'prov']


def preparar(historico, extension, saldos, noaa):
    panel = pd.read_csv(ROOT.parent/'panel_territorial.csv.gz')
    ids = panel[KEY].drop_duplicates().set_index(KEY).sort_index().index
    registros = pd.concat([pd.read_csv(archivo, parse_dates=['date']) for archivo in [historico, extension]])
    registros = registros[registros.tipo.isin(['LLUVIA INTENSA', 'INUNDACION', 'HUAYCO'])].copy()
    registros['mes'] = registros.date.dt.to_period('M')
    def tabla(datos, ultimo):
        return (datos.groupby(['mes', *KEY]).size().unstack(KEY)
                .reindex(index=pd.period_range('2003-01', ultimo, freq='M'),columns=ids).fillna(0))
    eventos = tabla(registros, '2025-12')
    danos = tabla(registros[registros.road.gt(0)], '2023-12').gt(0).astype(int)
    banco = pd.read_csv(saldos).groupby(['anio','departamento','provincia']).creditos_miles_soles.sum()
    temperaturas = pd.read_csv(noaa, sep=r'\s+')
    sal = {(int(x.iloc[0]),int(x.iloc[1])):(x.iloc[3],x.iloc[9]) for _,x in temperaturas.iterrows()}
    filas = []
    for year in [2024, 2025, 2026]:
        for month in range(1,5):
            now = pd.Period(f'{year}-{month:02}', freq='M')
            pasado = now-2
            d = danos.loc[:pasado]
            e = eventos.loc[:pasado]
            diff = abs(d.index.month-month)
            cerca = d[np.minimum(diff,12-diff)<=1]
            exactos = d[diff==0]
            for dep,prov in ids:
                exposure = banco.get((year-1,dep,prov),0)
                if exposure <= 0: continue
                a = d[dep,prov]
                temp1, temp34 = sal[pasado.year,pasado.month]
                filas.append(dict(date=str(now),year=year,month=month,dep=dep,prov=prov,exposición=exposure,
                    seasonal=(1+cerca[dep,prov].sum())/(len(cerca)+6),exact=(1+exactos[dep,prov].sum())/(len(exactos)+6),
                    recent=(a.iloc[-3:].sum()+1)/6,annual=(a.iloc[-12:].sum()+1)/16,life=(a.sum()+1)/(len(a)+6),
                    e1=np.log1p(e[dep,prov].iloc[-1]),e3=np.log1p(e[dep,prov].iloc[-3:].sum()),
                    regional=cerca[dep].to_numpy().mean(),regrecent=d[dep].iloc[-3:].to_numpy().mean(),
                    sst1=temp1,sst34=temp34,wet=temp1*int(dep in ['PIURA','LAMBAYEQUE','TUMBES','LA LIBERTAD']),
                    ms=np.sin(2*np.pi*month/12),mc=np.cos(2*np.pi*month/12),hasta_danos=str(d.index[-1]),hasta_eventos=str(e.index[-1])))
    pd.DataFrame(filas).to_csv(ROOT/'insumos.csv',index=False)


if __name__=='__main__':
    parser = argparse.ArgumentParser()
    for nombre in ['historico','extension','saldos','noaa']: parser.add_argument(nombre)
    preparar(**vars(parser.parse_args()))
