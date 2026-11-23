"""Dimensionar una bolsa común de plazas: prueba independiente del ranking territorial."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from sklearn.linear_model import QuantileRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline
from threadpoolctl import threadpool_limits
from modelo import data
ROOT=Path(__file__).resolve().parent
def pinball(y,a,q):
    v=y-a
    return np.maximum(q*v,(q-1)*v)
def run(q):
    d=data(); d=d[d['exposición']>0]
    panel=d.groupby(['date','year','month'],as_index=False).agg(n=('prov','size'),pos=('y','sum'),clima=('seasonal','mean'),actividad=('e3','mean'),sst1=('sst1','first'),sst34=('sst34','first'),ms=('ms','first'),mc=('mc','first'))
    panel['y']=panel.pos/panel.n
    rec=[]
    for i,row in panel.iterrows():
        if i<12:continue
        hist=panel.iloc[:i-1]
        delta=(hist.month-row.month).abs(); near=hist[np.minimum(delta,12-delta)<=1]; same=hist[delta==0]
        if not len(near):continue
        quant=lambda x: x.y.quantile(q,interpolation='higher')
        nearq=quant(near)
        # Rolling comparison adjusts the historical quantile by recent actual vs seasonal expectation.
        last=hist.tail(3)
        expected=hist.groupby('month').y.mean().reindex(last.month).mean()
        seasonaladjust=max(0,nearq+last.y.mean()-expected)
        rec.append(dict(**row.to_dict(),qseason=nearq,qsame=quant(same) if len(same) else nearq,
                        qyear=seasonaladjust, qrecent=quant(near.tail(9)), mean_recent=last.y.mean(),mean_season=near.y.mean()))
    panel=pd.DataFrame(rec)
    xcols=['sst1','sst34','ms','mc','clima','actividad','qseason','qyear','qrecent','mean_recent','mean_season']
    out=[]
    for year in range(2012,2024):
        train=panel[(panel.year<year)&~((panel.year==year-1)&(panel.month==12))]
        test=panel[(panel.year==year)&(panel.month<=4)].copy()
        for name,model in [
            ('arboles',HistGradientBoostingRegressor(loss='quantile',quantile=q,min_samples_leaf=6,max_leaf_nodes=4,max_iter=60,learning_rate=.07,l2_regularization=1,random_state=42)),
            ('lineal',make_pipeline(StandardScaler(),QuantileRegressor(quantile=q,alpha=.016,solver='highs')))]:
            model.fit(train[xcols],train.y);test[name]=model.predict(test[xcols])
        for name in ['qseason','qsame','qyear','qrecent','arboles','lineal']:
            slots=np.ceil(test[name].clip(0,1)*test.n-1e-8)
            for j,(_,r) in enumerate(test.iterrows()):
                actual=r.pos; selected=int(slots.iloc[j])
                out.append(dict(q=q,year=year,date=r.date,method=name,n=r.n,real=actual,cupos=selected,
                                loss=pinball(actual,selected,q),deficit=max(0,actual-selected),
                                exceso=max(0,selected-actual),suficiente=actual<=selected))
    return pd.DataFrame(out)
if __name__=='__main__':
    with threadpool_limits(limits=1): t=pd.concat([run(.9),run(.8)],ignore_index=True)
    t.to_csv(ROOT/'tesoreria_decisiones.csv',index=False)
    for q,ds in t.groupby('q'):
        for a,b in [(2012,2015),(2016,2020),(2021,2023),(2016,2023)]:
            scores=ds[ds.year.between(a,b)].groupby('method')[['loss','deficit','exceso','suficiente','cupos']].mean()
            print(q,a,b,scores.round(3).sort_values('loss').to_string())
