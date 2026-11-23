"""Decisión territorial mensual, validación 2012–15 y evaluación posterior con parámetros congelados."""
from pathlib import Path
import sys
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from threadpoolctl import threadpool_limits

ROOT=Path(__file__).resolve().parent
NORTE=['LA LIBERTAD','PIURA','LAMBAYEQUE','CAJAMARCA','ANCASH','AMAZONAS','TUMBES','SAN MARTIN']
TIPOS=['LLUVIA INTENSA','HUAYCO','INUNDACION']
def reconstruir(historico, extension, saldos, noaa):
    extend=True
    target='road'
    e=pd.read_csv(historico,parse_dates=['date'])
    e=e[e.dep.isin(NORTE)&e.tipo.isin(TIPOS)]
    b=pd.read_csv(saldos)
    b=b[b.departamento.isin(NORTE)].groupby(['anio','departamento','provincia']).creditos_miles_soles.sum()
    end='2020-12' if not extend else '2023-12'
    index=pd.period_range('2003-01',end,freq='M')
    provinces=sorted(set((d,p) for d,p in zip(e.dep,e.prov))|set((d,p) for y,d,p in b.index))
    if extend:
        extra=pd.read_csv(extension,parse_dates=['date'])
        extra=extra[(extra.date.dt.year.between(2021,2023))&extra.dep.isin(NORTE)&extra.tipo.isin(TIPOS)]
        e=pd.concat([e,extra],ignore_index=True)
    period=e.date.dt.to_period('M')
    event=e.groupby([period,'dep','prov']).size().unstack(['dep','prov']).reindex(index=index,columns=provinces).fillna(0)
    road=e[e[target]>0].groupby([period,'dep','prov']).size().unstack(['dep','prov']).reindex(index=index,columns=provinces).fillna(0)
    weather=pd.read_csv(noaa,sep=r'\s+')
    sst={(int(row.iloc[0]),int(row.iloc[1])):[float(row.iloc[3]),float(row.iloc[9])] for _,row in weather.iterrows()}
    out=[]; depgroups=np.array([d for d,p in provinces]); targets=(road.values>0).astype(float)
    for t,now in enumerate(index):
        if now.year <2007: continue
        # Día 1 del mes t, sin estimaciones del mes t-1 ni del propio t.
        last=t-2; old=np.arange(0,last+1); prev=now-2; sst1,sst34=sst[(prev.year,prev.month)]
        monthmask=np.array([p.month for p in index[:last+1]])
        distance=abs(monthmask-now.month); distance=np.minimum(distance,12-distance)
        near=old[distance<=1]; same=old[distance==0]
        seasonal=(targets[near].sum(0)+1)/(len(near)+6)
        exact=(targets[same].sum(0)+1)/(len(same)+6)
        recent=(targets[last-2:last+1].sum(0)+1)/6
        annual=(targets[last-11:last+1].sum(0)+1)/16
        lifetime=(targets[:last+1].sum(0)+1)/(last+7)
        e1=np.log1p(event.values[last]); e3=np.log1p(event.values[last-2:last+1].sum(0))
        for j,(dept,prov) in enumerate(provinces):
            neighbors=depgroups==dept
            # Regional seasonal probability includes all jurisdictions, including own.
            regional=targets[np.ix_(near,neighbors)].mean()
            regrecent=targets[last-2:last+1,neighbors].mean()
            exposure=b.get((now.year-1,dept,prov),0)
            out.append(dict(date=str(now),year=now.year,month=now.month,dep=dept,prov=prov,
                exposición=exposure, y=int(targets[t,j]),seasonal=seasonal[j],exact=exact[j],recent=recent[j],
                annual=annual[j],life=lifetime[j],e1=e1[j],e3=e3[j],regional=regional,regrecent=regrecent,
                sst1=sst1,sst34=sst34,wet=sst1*int(dept in ['PIURA','LAMBAYEQUE','TUMBES','LA LIBERTAD']),
                ms=np.sin(2*np.pi*now.month/12),mc=np.cos(2*np.pi*now.month/12)))
    return pd.DataFrame(out)

if __name__=='__main__':
    if len(sys.argv)!=5:
        raise SystemExit("Uso: python reconstruir_panel.py historico.csv extension.csv saldos.csv sst.txt")
    reconstruir(*sys.argv[1:]).to_csv(ROOT/'panel_territorial.csv.gz',index=False,compression=dict(method="gzip",mtime=0))
