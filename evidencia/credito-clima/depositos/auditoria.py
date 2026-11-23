"""Sensibilidad de las selecciones originales, sin reordenar ni reentrenar."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from prueba import ROOT, features, KEY


def office_changes(path):
    df=pd.read_csv(path).rename(columns={'fecha':'date','departamento':'dep','provincia':'prov'})
    df['date']=pd.PeriodIndex(df.date,freq='M')
    codes=df.groupby(KEY).oficina.agg(lambda g:tuple(sorted(g)))
    changes=[]
    for (d,dep,prov),current in codes.items():
        if current!=codes.get((d-1,dep,prov)) or current!=codes.get((d-2,dep,prov)):
            changes.append(dict(date=str(d),dep=dep,prov=prov))
    pd.DataFrame(changes).to_csv(ROOT/'cambios_oficinas.csv',index=False)


def audit():
    panel=features(pd.read_csv(ROOT/'saldos.csv.gz'))
    panel=panel[(panel.date>='2019-01')&(panel.date<='2026-04')]
    codes=pd.read_csv(ROOT/'cambios_oficinas.csv').assign(cambia=True)
    panel=panel.merge(codes,on=KEY,how='left')
    print('filas candidatas, faltantes',len(panel),panel.caida.isna().sum(),panel.loc[panel.caida.isna(),KEY].to_dict('records'))
    print('cierres de saldo cero observados',pd.read_csv(ROOT/'saldos.csv.gz').query('depositos==0').shape[0])
    traza=pd.read_csv(ROOT/'decisiones.csv').loc[lambda d:d.date>='2019-01']
    scenarios={'principal':panel.caida.notna(),'sin_2020':panel.year.ne(2020),'sin_2023':panel.year.ne(2023),
        'sin_2020_y_2023':~panel.year.isin([2020,2023]),'sin_trujillo':panel.prov.ne('TRUJILLO'),
        'sin_abril_2020':panel.date.ne('2020-04'),'oficinas_identicas':panel.cambia.isna()}
    rng=np.random.default_rng(20261122)
    rows=[]
    for name,use in scenarios.items():
        d=panel[use&panel.caida.notna()];obs=traza.merge(d[KEY+['caida']],on=KEY)
        acc=obs.groupby([obs.date.str[:4],'metodo']).caida.sum().unstack()
        den=d.groupby(d.date.str[:4]).caida.sum()
        gain=acc.banca_clima-acc.banca
        loc=rng.integers(0,len(den),(20000,len(den)))
        dice=100*gain.to_numpy()[loc].sum(axis=1)/den.to_numpy()[loc].sum(axis=1)
        lo,hi=np.percentile(dice,[2.5,97.5]); main=100*gain.sum()/den.sum()
        rows.append(dict(escenario=name,provincia_meses=len(d),total_caidas_miles=den.sum(),
            captura_banca_miles=acc.banca.sum(),captura_clima_miles=acc.banca_clima.sum(),delta_pp=main,li95=lo,ls95=hi))
        if name=='principal':
            annual=acc.assign(denominador=den,delta_clima_miles=gain)
            annual.to_csv(ROOT/'por_campana.csv');print(annual.round(1).to_string())
    pd.DataFrame(rows).to_csv(ROOT/'sensibilidad.csv',index=False)
    print(pd.DataFrame(rows)[['escenario','delta_pp','li95','ls95']].round(3).to_string(index=False))


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--oficinas');args=p.parse_args()
    if args.oficinas:office_changes(args.oficinas)
    audit()
