"""Pronóstico fuera de muestra de descensos mensuales netos de depósitos por provincia."""
import argparse
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingRegressor
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parent
BANK = ['tamano','volatilidad','tendencia','media3','estacional','bruto3','bruto12','oficinas_conocidas','sen','cos']
CLIMATE = ['seasonal','exact','recent','annual','e1','e3','regional','regrecent','sst1','sst34','wet']
KEY = ['date','dep','prov']
BASE = ['saldo','volatilidad','tendencia_mes']


def climate():
    path=ROOT.parent/'territorio'
    first=pd.read_csv(path/'panel_territorial.csv.gz',float_precision='round_trip')
    recent=pd.read_csv(path/'mtc'/'insumos.csv',float_precision='round_trip')
    return pd.concat([first, recent],ignore_index=True).loc[lambda d: d['exposición']>0,KEY+CLIMATE]


def normalize(path):
    raw=pd.read_csv(path).rename(columns={'fecha':'date','departamento':'dep','provincia':'prov','depositos_miles_soles':'depositos'})
    ambito=climate()['dep'].unique()
    raw=raw[raw.dep.isin(ambito)][KEY+['depositos','oficinas']].copy()
    raw.date=raw.date.str[:7]
    raw.sort_values(KEY).to_csv(ROOT/'saldos.csv.gz',index=False,compression={'method':'gzip','mtime':0})


def features(input_data):
    monthly=[]
    source=input_data.sort_values(KEY).copy()
    source['periodo']=pd.PeriodIndex(source.date,freq='M')
    latest=source.periodo.max()
    for (dep,prov),d in source.groupby(['dep','prov']):
        g=d.set_index('periodo').reindex(pd.period_range(d.periodo.min(),latest,freq='M'))
        levels=g.depositos.where(g.depositos>0); counts=g.oficinas
        ret=levels.pct_change(fill_method=None)
        down=(-ret).clip(lower=0)
        known=levels.shift(2)
        value=pd.DataFrame(index=g.index)
        value['habitual']=down.shift(2).rolling(23,min_periods=23).mean()
        value['volatilidad']=ret.shift(2).rolling(23,min_periods=23).std()
        value['tendencia']=ret.shift(2)
        value['media3']=down.shift(2).rolling(3).mean()
        # Historial de esos mismos meses en los dos años previos.
        value['estacional']=(down.shift(12)+down.shift(24))/2
        value['bruto3']=levels.shift(2)/levels.shift(5)-1
        value['bruto12']=levels.shift(2)/levels.shift(14)-1
        value['oficinas_conocidas']=counts.shift(2)
        value['saldo_conocido']=known; value['tamano']=np.log1p(known)
        value['sen']=np.sin(2*np.pi*g.index.month/12); value['cos']=np.cos(2*np.pi*g.index.month/12)
        value['caida']=(levels.shift(1)-levels).clip(lower=0); value['cambio_neto']=levels-levels.shift(1)
        value['estable_al_medir']=(counts.eq(counts.shift(1))&counts.eq(counts.shift(2)))
        # 24 cierres positivos y doce cierres recientes con igual número de oficinas.
        stable=(counts.shift(2).rolling(12).min()==counts.shift(2).rolling(12).max())
        complete=known.rolling(24).count().eq(24)
        keep=complete&stable&(g.index.month<=4)
        value=value[keep].dropna(subset=BANK+['habitual']).copy()
        value['dep']=dep;value['prov']=prov;value['date']=value.index.astype(str)
        monthly.append(value)
    panel=pd.concat(monthly,ignore_index=True).merge(climate(),on=KEY,how='inner',validate='one_to_one')
    panel['year']=panel.date.str[:4].astype(int)
    panel['saldo']=panel.saldo_conocido
    panel['tendencia_mes']=panel.saldo*(.50*panel.habitual+.25*panel.estacional+.25*panel.media3)
    return panel


def models(panel):
    x=pd.concat([panel[BANK+['habitual']],pd.get_dummies(panel.dep,dtype=float)],axis=1)
    z=pd.concat([x,panel[CLIMATE]],axis=1)
    years=[]
    for year in range(2016,panel.year.max()+1):
        train=panel.year.lt(year)&panel.caida.notna();test=panel.year.eq(year)
        if train.sum()<40 or not test.any():continue
        output=panel[test].copy()
        y=panel.loc[train,'caida']/panel.loc[train,'saldo_conocido']
        for name,variables in [('banca',x),('banca_clima',z)]:
            reg=HistGradientBoostingRegressor(max_iter=80,max_leaf_nodes=5,min_samples_leaf=35,
                l2_regularization=3,learning_rate=.05,random_state=42)
            reg.fit(variables[train],y)
            output[name]=reg.predict(variables[test]).clip(0)*output.saldo_conocido
        output['volatilidad']=output.saldo*output.volatilidad
        years.append(output)
    return pd.concat(years,ignore_index=True)


def evaluate(predictions):
    records=[]
    for date,group in predictions.groupby('date'):
        dest=group.caida.sum(min_count=1)
        for name in BASE+['banca','banca_clima']:
            selected=group.sort_values([name,'dep','prov'],ascending=[False,True,True]).head(3)
            for k,row in enumerate(selected.itertuples(),1):
                records.append(dict(date=date,metodo=name,puesto=k,dep=row.dep,prov=row.prov,
                    cambio_neto_miles=row.cambio_neto,caida_miles=row.caida,oficinas_estables_al_medir=row.estable_al_medir,
                    caida_universo_miles=dest,candidatas=len(group),etiquetadas=group.caida.notna().sum()))
    traza=pd.DataFrame(records)
    traza.to_csv(ROOT/'decisiones.csv',index=False)
    monthly=traza.groupby(['date','metodo']).agg(captura=('caida_miles','sum'),total=('caida_universo_miles','first')).reset_index()
    windows={'desarrollo':('2016-01','2018-04'),'prueba_1':('2019-01','2022-04'),'prueba_2':('2023-01','2026-04'),
        'estres_2017_desarrollo':('2017-01','2017-04'),'estres_2023_prueba':('2023-01','2023-04')}
    rows=[]
    for bloque,(start,end) in windows.items():
        subset=monthly[monthly.date.between(start,end)]
        for method,group in subset.groupby('metodo'):
            rows.append(dict(bloque=bloque,metodo=method,meses=len(group),captura_miles=group.captura.sum(),
                denominador_miles=group.total.sum(),porcentaje=100*group.captura.sum()/group.total.sum()))
    result=pd.DataFrame(rows)
    result.to_csv(ROOT/'resultados.csv',index=False)
    print(result.pivot(index='bloque',columns='metodo',values='porcentaje').round(2).to_string())
    print('Años de prueba completos:',sorted(monthly.date.unique()))


if __name__=='__main__':
    parser=argparse.ArgumentParser(); parser.add_argument('--sbs'); args=parser.parse_args()
    if args.sbs: normalize(args.sbs)
    sample=pd.read_csv(ROOT/'saldos.csv.gz')
    with threadpool_limits(limits=1): evaluate(models(features(sample)))
