"""Valida geográficamente la política de Chicama sin cambiar ventanas ni modelos.

Uso: python validacion_cuencas.py CAMELS-PE_v1.0.1.zip
"""
import argparse
from functools import lru_cache
from pathlib import Path
from zipfile import ZipFile

import numpy as np
import pandas as pd
from threadpoolctl import threadpool_limits
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

from prueba import ROOT, decisions, features, forecast_scores, measure


NORTE = {"Cuenca Tumbes", "Cuenca Chira", "Cuenca Piura", "Cuenca Chancay-Lambayeque",
         "Cuenca Jequetepeque", "Cuenca Santa"}
PERIODOS = [('1998','2013',730,4),('2014','2017-12-28',365,2),
            ('2018','2021-12-28',180,2),('2022','2025-12-28',180,2)]
HORIZONTE = 1


def cobertura(z):
    stations = pd.read_csv(z.open('CAMELS-PE/01_metadata/stations.csv')).set_index('gauge_id')
    stations = stations[(stations.gauge_region == 'Pacific') & (stations.name_cat != 'Cuenca Chicama')]

    @lru_cache(maxsize=None)
    def aforo(gauge):
        member = f'CAMELS-PE/03_timeseries/by_catchment/{gauge}.csv'
        data = pd.read_csv(z.open(member),usecols=['date','flow_obs'],index_col='date',parse_dates=['date']).flow_obs
        return data.where(data >= 0)

    rows, pares = [], {}
    for i, row in stations.iterrows():
        j = row.downstream_gauge_id
        if j not in stations.index or stations.loc[j].name_cat != row.name_cat:
            continue
        # Los alias corresponden a aguas arriba y abajo y reutilizan el diseño de Chicama.
        df = pd.DataFrame({'tambo':aforo(i),'salinar':aforo(j)}).sort_index().asfreq('D').loc['1998':'2025']
        disponibles = features(df,0).notna().all(axis=1)
        r = {'cuenca':row.name_cat,'arriba_id':i,'abajo_id':j,'arriba':row.gauge_name,
             'abajo':stations.loc[j].gauge_name,'norte':row.name_cat in NORTE}
        ok = True
        for ini,fin,min_dias,min_anios in PERIODOS:
            m = disponibles.loc[ini:fin]
            dias = int(m.sum())
            anios = int((m.groupby(m.index.year).sum() >= 30).sum())
            r['dias_'+ini] = dias
            r['anios_'+ini] = anios
            ok = ok and dias >= min_dias and anios >= min_anios
        r['elegible'] = ok
        rows.append(r)
        if ok:
            pares[(i,j)] = df
    return pd.DataFrame(rows), pares


def calibrar(serie, target):
    # Evita recalcular todos los episodios observables para cada umbral. Al
    # separar los avisos por 4 días, sus ventanas de 2 días no se superponen.
    cal = serie.loc['2014':'2017-12-28']
    best = None
    for threshold in np.r_[np.quantile(cal,np.linspace(.65,.999,85)),np.inf]:
        avisos = decisions(cal.index,cal.values,threshold)
        y = target.reindex(avisos)
        falsos = int(y.eq(0).sum())
        if falsos <= 12:
            key = (int(y.eq(1).sum()), -falsos, -int(y.isna().sum()), threshold)
            if best is None or key > best:
                best = key
    return best[-1]


def controles_adicionales(df, lag, target, scores):
    # Controles de sensibilidad posteriores al resultado principal. Conservan
    # exactamente el mismo calendario, población, regularización y fin de ajuste.
    fechas=scores['persistencia'].index
    xx=features(df,lag).loc[fechas]
    xs=xx[[c for c in xx.columns if c.startswith('salinar') or c in ('sen','cos')]]
    tr=target.loc[fechas].notna() & (fechas < pd.Timestamp('2014-01-01')-pd.Timedelta(days=HORIZONTE+1))
    q=df.salinar
    y=np.log1p(pd.concat([q.shift(-HORIZONTE),q.shift(-HORIZONTE-1)],axis=1).max(axis=1))
    modelo=make_pipeline(StandardScaler(),Ridge(alpha=2)).fit(xs[tr],y.loc[xs.index[tr]])
    scores['sens_lineal_un_aforo']=pd.Series(modelo.predict(xs),index=fechas)
    scores['sens_nivel_mas_tendencia']=2*q.shift(lag).loc[fechas]-q.shift(lag+1).loc[fechas]


def main(archivo,salida):
    with ZipFile(archivo) as z:
        cob,pares = cobertura(z)
    candidatas = cob[cob.elegible].copy()
    if candidatas.norte.any():
        candidatas = candidatas[candidatas.norte]
    resultados, trazas = [], []
    for _,par in candidatas.iterrows():
        df = pares[(par.arriba_id,par.abajo_id)]
        print(par.cuenca,par.arriba,par.abajo,flush=True)
        for lag in (0,1):
            q,onset,target,scores = forecast_scores(df,HORIZONTE,lag)
            controles_adicionales(df,lag,target,scores)
            for metodo,score in scores.items():
                umbral = calibrar(score,target)
                for a,b,_,_ in PERIODOS[1:]:
                    part = score.loc[a:b]
                    lista = decisions(part.index,part.values,umbral)
                    conteos, diario = measure(onset,target,part.index,lista,HORIZONTE)
                    resultados.append(dict(cuenca=par.cuenca,arriba=par.arriba,abajo=par.abajo,
                                           desde=a,hasta=b,rezago=lag,metodo=metodo,umbral_aforo=q,
                                           umbral_aviso=umbral,dias_emisibles=len(part),**conteos))
                    for dia,estado,evento in diario:
                        trazas.append(dict(cuenca=par.cuenca,arriba=par.arriba,abajo=par.abajo,metodo=metodo,
                                           rezago=lag,fecha=dia,estado=estado,fecha_evento=evento))
    salida.mkdir(exist_ok=True,parents=True)
    cob.to_csv(salida/'cobertura_cuencas.csv',index=False)
    pd.DataFrame(resultados).to_csv(salida/'validacion_cuencas.csv',index=False)
    pd.DataFrame(trazas).to_csv(salida/'avisos_cuencas.csv',index=False)


if __name__ == '__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('archivo',type=Path)
    p.add_argument('--salida',type=Path,default=ROOT)
    args=p.parse_args()
    with threadpool_limits(limits=1):
        main(args.archivo,args.salida)
