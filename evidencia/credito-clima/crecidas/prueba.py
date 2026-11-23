"""Evalúa alarmas de inicio de crecida del Chicama con dos aforos observados."""
from pathlib import Path
import argparse
import zipfile
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression, Ridge
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

ROOT=Path(__file__).resolve().parent
GAUGES={'tambo':'PE_47E0A2A8','salinar':'PE_211001'}

def extract(path):
    data={}
    with zipfile.ZipFile(path) as z:
        stations=pd.read_csv(z.open('CAMELS-PE/01_metadata/stations.csv')).set_index('gauge_id')
        assert stations.loc[GAUGES['tambo'],'downstream_gauge_id']==GAUGES['salinar']
        assert stations.loc[GAUGES['salinar'],'upstream_gauge_id']==GAUGES['tambo']
        for name,gauge in GAUGES.items():
            member=f'CAMELS-PE/03_timeseries/by_catchment/{gauge}.csv'
            s=pd.read_csv(z.open(member),index_col='date',parse_dates=['date']).flow_obs
            data[name]=s.where(s>=0)
    pd.DataFrame(data).loc['1998':].to_csv(ROOT/'aforos.csv.gz',compression=dict(method='gzip',mtime=0))

def features(series,lag):
    x={}
    for name in GAUGES:
        s=np.log1p(series[name]).shift(lag)
        x[name]=s
        x[name+'1']=s.shift(1)
        x[name+'2']=s.shift(2)
        x[name+'3']=s.shift(3)
        x[name+'_cambio']=s-s.shift(1)
        x[name+'_semana']=s.rolling(7,min_periods=5).mean()
    angle=2*np.pi*series.index.dayofyear/365.25
    x['sen']=np.sin(angle); x['cos']=np.cos(angle)
    return pd.DataFrame(x,index=series.index)

def dates_and_target(q,threshold,horizon):
    # Un episodio empieza después de tres días seguidos por debajo del umbral.
    previous=q.shift(1).rolling(3,min_periods=3).max()
    observed_onset=((q>threshold)&(previous<=threshold)).astype(float).where(q.notna()&previous.notna())
    outcomes=pd.concat([observed_onset.shift(-horizon),observed_onset.shift(-horizon-1)],axis=1)
    target=outcomes.max(axis=1).where(outcomes.notna().all(axis=1))
    return observed_onset,target

def decisions(dates,scores,threshold):
    alerts=[]; year=0; count=0; prev=None
    for date,score in zip(dates,scores):
        if date.year!=year:
            year=date.year;count=0
        if score<threshold or count>=8 or (prev is not None and (date-prev).days<4):
            continue
        alerts.append(date);prev=date;count+=1
    return alerts

def measure(onset,target,issue_dates,alerts,lead):
    onset_days=set(onset.index[onset.eq(1)])
    possible={d+pd.Timedelta(days=lag) for d in issue_dates if pd.notna(target.at[d]) for lag in [lead,lead+1]}
    eligible=onset_days.intersection(possible)
    hit=set(); false=unknown=0; records=[]
    for d in alerts:
        window=[d+pd.Timedelta(days=l) for l in [lead,lead+1]]
        if pd.isna(target.at[d]):
            unknown+=1;status='sin etiqueta'; event=None
        elif any(e in onset_days for e in window):
            event=next(e for e in window if e in onset_days);hit.add(event);status='a tiempo'
        else:
            false+=1;status='falsa';event=None
        records.append((str(d.date()),status,str(event.date()) if event is not None else ''))
    return dict(avisos=len(alerts),aciertos=len(hit),falsos=false,desconocidos=unknown,
                evaluables=len(eligible)),records

def forecast_scores(df,lead,lag):
    q=df.salinar
    cutoff=q.loc['1998':'2013'].quantile(.95)
    onset,target=dates_and_target(q,cutoff,lead)
    x=features(df,lag)
    eligible=x.notna().all(axis=1)&(q.shift(lag)<=cutoff)
    train=eligible&target.notna()&(df.index < pd.Timestamp('2014-01-01')-pd.Timedelta(days=lead+1))
    common=lambda model:make_pipeline(StandardScaler(),model)
    models={'lineal_dos_aforos':common(Ridge(alpha=2)),
            'analogos_dos_aforos':common(KNeighborsRegressor(n_neighbors=45,weights='distance')),
            'logistica_dos_aforos':common(LogisticRegression(C=.3,max_iter=1000)),
            'boosting_dos_aforos':HistGradientBoostingClassifier(max_iter=90,max_leaf_nodes=6,
                         min_samples_leaf=30,l2_regularization=2,learning_rate=.06,random_state=42)}
    vals={}; lineartarget=np.log1p(pd.concat([q.shift(-lead),q.shift(-lead-1)],axis=1).max(axis=1))
    for modelname,model in models.items():
        y=lineartarget if modelname.startswith('lineal') else target
        model.fit(x.loc[train],y.loc[train])
        xx=x.loc[eligible]
        scores=model.predict_proba(xx)[:,1] if hasattr(model,'predict_proba') else model.predict(xx)
        vals[modelname]=pd.Series(scores,index=xx.index)
    vals['persistencia']=q.shift(lag)[eligible]
    return cutoff,onset,target,vals

def experiment(df,lead,lag):
    cutoff,onset,target,vals=forecast_scores(df,lead,lag)
    measures=[]; logs=[]
    for name,values in vals.items():
        cal=values.loc['2014':'2017-12-28']
        best=None
        # El umbral operativo se elige solo con fechas de calibración. Máx. 12 falsos en 4 años.
        for t in np.r_[np.quantile(cal,np.linspace(.65,.999,85)),np.inf]:
            m,_=measure(onset,target,cal.index,decisions(cal.index,cal.values,t),lead)
            if m['falsos']>12:continue
            rank=(m['aciertos'],-m['falsos'],-m['desconocidos'],t)
            if best is None or rank>best[0]:best=rank,t
        t=best[1]
        for a,b,label in [('2014','2017-12-28','calibración'),('2018','2021-12-28','2018–2021'),('2022','2025-12-28','2022–2025')]:
            part=values.loc[a:b]
            m,r=measure(onset,target,part.index,decisions(part.index,part.values,t),lead)
            block=onset.loc[a:b]
            measures.append(dict(ventana=label,horizonte=lead,rezago=lag,metodo=name,umbral_aforo=cutoff,
                                 umbral_aviso=t,inicios_observados=int(block.sum()),dias_emisibles=len(part),**m))
            for d,st,event in r: logs.append(dict(ventana=label,horizonte=lead,rezago=lag,metodo=name,fecha_aviso=d,resultado=st,fecha_evento=event))
    return measures,logs

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--archivo-camels',type=Path)
    args=parser.parse_args()
    if args.archivo_camels:extract(args.archivo_camels)
    df=pd.read_csv(ROOT/'aforos.csv.gz',index_col='date',parse_dates=['date'])
    assert df.index.is_unique and df.index.equals(pd.date_range(df.index.min(),df.index.max()))
    results=[];alerts=[]
    with threadpool_limits(limits=1):
        for lead,lag in [(2,0),(2,1),(1,0)]:
            r,a=experiment(df,lead,lag);results.extend(r);alerts.extend(a)
    result=pd.DataFrame(results);result.to_csv(ROOT/'resultados.csv',index=False)
    pd.DataFrame(alerts).to_csv(ROOT/'avisos.csv',index=False)
    print(result[(result.horizonte==2)&(result.rezago==0)].to_string(index=False))
