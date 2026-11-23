"""Decisión territorial mensual, validación 2012–15 y evaluación posterior con parámetros congelados."""
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from threadpoolctl import threadpool_limits

ROOT=Path(__file__).resolve().parent
def data():
    """Variables históricas, etiqueta y saldo provincial; todos los meses con y sin emergencia."""
    return pd.read_csv(ROOT/'panel_territorial.csv.gz', float_precision='round_trip')

def predictions(df):
    X=pd.concat([df[['seasonal','exact','recent','annual','life','e1','e3','regional','regrecent','sst1','sst34','wet','ms','mc']],
                 pd.get_dummies(df.dep,dtype=float)],axis=1)
    dfs=[]
    for year in range(2012,df.year.max()+1):
        tr=df.year<year
        # Evitar la etiqueta diciembre del año previo para decisión de enero bajo el embargo mensual.
        tr=tr&~((df.year==year-1)&(df.month==12))
        te=(df.year==year)&(df.month<=4)&(df['exposición']>0)
        d=df[te].copy()
        for name,model in [
            ('logit',make_pipeline(StandardScaler(),LogisticRegression(C=.3,max_iter=1000))),
            ('boost',HistGradientBoostingClassifier(max_iter=100,learning_rate=.07,l2_regularization=2,max_leaf_nodes=7,random_state=42)),
        ]:
            model.fit(X[tr],df.y[tr]); d[name]=model.predict_proba(X[te])[:,1]*d['exposición']
        s=d.seasonal
        for name,multiplier in [('saldo',1),('estacional',s),('persistencia',d.recent),
              ('hibrido',.55*s+.25*d.recent+.20*d.annual),('empirico',.55*s+.25*d.exact+.20*d.regional)]:
            d[name]=multiplier*d['exposición']
        d['realizado']=d.y*d['exposición']
        dfs.append(d)
    return pd.concat(dfs)

def metric(dfs,names):
    records=[]
    for date,d in dfs.groupby('date'):
        for name in names:
            picked=d.sort_values([name,'dep','prov'],ascending=[False,True,True]).head(3)
            records.append(dict(date=date,method=name,cap=picked.realizado.sum(),hits=int(picked.y.sum()),selected=' | '.join(picked.prov),observed=' | '.join(picked.loc[picked.y>0,'prov']),total=d.realizado.sum()))
    return pd.DataFrame(records)
if __name__=='__main__':
    with threadpool_limits(limits=1):
        scores=predictions(data())
        methods=['saldo','estacional','persistencia','hibrido','empirico','logit','boost','realizado']
        decisions=metric(scores,methods)
    decisions.to_csv(ROOT/'decisiones_territoriales.csv', index=False)
