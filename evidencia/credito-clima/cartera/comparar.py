"""Comparación retrospectiva de saldos mensuales en provincias con y sin daño vial registrado."""
import argparse
from pathlib import Path

import numpy as np
import pandas as pd

SALDOS = ('depositos_miles_soles', 'creditos_miles_soles')
VENTANAS = {'previo':(-3,-1), 'mes':(-1,0), 'a_tres':(-1,3)}
LLAVES = ['dep','prov','date']


def armar(archivo_sbs, archivo_eventos):
    ext = pd.read_csv(archivo_eventos,usecols=LLAVES+['y'])
    sbs = pd.read_csv(archivo_sbs).rename(columns={'departamento':'dep','provincia':'prov','fecha':'date'})
    for tabla in (ext,sbs):
        tabla['date']=pd.PeriodIndex(tabla.date,freq='M')
        assert not tabla.duplicated(LLAVES).any()
    ext = ext.sort_values(LLAVES)
    df = ext.merge(sbs,on=LLAVES,how='left',validate='one_to_one')
    grupo = df.groupby(['dep','prov'],sort=False)
    assert (grupo.date.diff().dropna()==pd.offsets.MonthEnd(1)).all()
    ventanas = {}
    for h in range(-3,4):
        for col in ['y','oficinas',*SALDOS]:
            ventanas[col,h]=grupo[col].shift(-h)
    completa = pd.Series(True,index=df.index)
    sin_incidente = pd.Series(True,index=df.index)
    for h in range(-3,4):
        completa &= ventanas['oficinas',h].eq(df.oficinas)
        for s in SALDOS:
            completa &= ventanas[s,h].gt(0)
        if h >= -2:
            sin_incidente &= ventanas['y',h].eq(0)
    df['episodio']=df.y.eq(1) & ventanas['y',-1].eq(0) & ventanas['y',-2].eq(0)
    df['control']=sin_incidente
    for s in SALDOS:
        df[s+'_base']=np.log(ventanas[s,-1].where(ventanas[s,-1].gt(0)))
        for nombre,(a,b) in VENTANAS.items():
            df[s+'_'+nombre]=100*(ventanas[s,b]/ventanas[s,a].where(ventanas[s,a].gt(0))-1)
    m=df.date.dt.month.le(4)&df.date.dt.year.between(2012,2023)
    cuentas = dict(incidencias_inicio_con_oficina=int((m&df.episodio&df.oficinas.gt(0)).sum()),
                   inicios_con_siete_saldos_y_oficinas_estables=int((m&df.episodio&completa).sum()))
    return df[m&completa&(df.episodio|df.control)].copy(),cuentas


def emparejar(df):
    registros=[]
    for (date,dep,oficinas),d in df.groupby(['date','dep','oficinas']):
        tr,ct=d[d.episodio],d[d.control]
        candidatos=[]
        for i,row in tr.iterrows():
            for j,c in ct.iterrows():
                diffs=np.array([row[s+'_base']-c[s+'_base'] for s in SALDOS])
                if np.all(np.abs(diffs)<=np.log(2)):
                    candidatos.append((float(np.linalg.norm(diffs)),row.prov,c.prov,i,j))
        usados_t,usados_c=set(),set()
        for dist,tr_name,ct_name,i,j in sorted(candidatos):
            if i in usados_t or j in usados_c:
                continue
            usados_t.add(i)
            usados_c.add(j)
            tr_row,ct_row=d.loc[i],d.loc[j]
            record={'fecha':str(date),'departamento':dep,'provincia_evento':tr_name,
                    'provincia_comparacion':ct_name,'oficinas':int(oficinas),'distancia_log':dist}
            for s in SALDOS:
                for v in VENTANAS:
                    k=s+'_'+v
                    record[k+'_evento']=tr_row[k]
                    record[k+'_control']=ct_row[k]
                    record[k+'_diferencia']=tr_row[k]-ct_row[k]
            registros.append(record)
    return pd.DataFrame(registros)


def resumen(pares):
    datos=[]
    r=np.random.default_rng(6721)
    anos=pd.to_datetime(pares.fecha).dt.year
    campaigns=sorted(set(anos))
    draws=r.choice(campaigns,size=(10000,len(campaigns)),replace=True)
    for s in SALDOS:
        for v in VENTANAS:
            k=s+'_'+v
            d=pares[k+'_diferencia']
            sums=d.groupby(anos).sum()
            n=d.groupby(anos).size()
            medias=sums.loc[draws.ravel()].to_numpy().reshape(draws.shape).sum(1)/n.loc[draws.ravel()].to_numpy().reshape(draws.shape).sum(1)
            ci=np.percentile(medias,[2.5,97.5])
            datos.append(dict(saldo=s,ventana=v,pares=len(d),campanas=len(campaigns),
                              media_evento=pares[k+'_evento'].mean(),media_control=pares[k+'_control'].mean(),
                              diferencia_pp=d.mean(),mediana_diferencias_pp=d.median(),
                              intervalo_bajo_pp=ci[0],intervalo_alto_pp=ci[1]))
    return pd.DataFrame(datos)


def efectos_fijos(df):
    # Efectos de provincia y mes-año en las mismas observaciones estables de
    # inicio o comparación. Intervalo agrupado por provincia (orientativo).
    from scipy.stats import t
    units=df.dep+'|'+df.prov
    dummies=lambda a:pd.get_dummies(a,drop_first=True,dtype=float).to_numpy()
    X=np.column_stack([np.ones(len(df)),df.episodio.to_numpy(float),dummies(units),dummies(df.date.astype(str))])
    bread=np.linalg.pinv(X.T@X)
    ranks=np.linalg.matrix_rank(X)
    z=bread[1]@X.T
    etiquetas=np.array(units)
    clusters=np.unique(etiquetas)
    finite=len(clusters)/(len(clusters)-1)*(len(X)-1)/(len(X)-ranks)
    records=[]
    for s in SALDOS:
        for v in VENTANAS:
            yy=df[s+'_'+v].to_numpy()
            beta=np.linalg.lstsq(X,yy,rcond=None)[0]
            resid=yy-X@beta
            aportes=z*resid
            se=np.sqrt(finite*sum(aportes[etiquetas==g].sum()**2 for g in clusters))
            margen=t.ppf(.975,len(clusters)-1)*se
            records.append(dict(saldo=s,ventana=v,provincia_meses=len(yy),inicios=int(df.episodio.sum()),
                                provincias=len(clusters),diferencia_pp=beta[1],intervalo_bajo_pp=beta[1]-margen,
                                intervalo_alto_pp=beta[1]+margen))
    return pd.DataFrame(records)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sbs',type=Path)
    parser.add_argument('territorio',type=Path)
    parser.add_argument('--salida',type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    df,cuentas=armar(args.sbs,args.territorio)
    pares=emparejar(df)
    print(cuentas)
    print('Pares',len(pares),'campañas',pd.to_datetime(pares.fecha).dt.year.nunique())
    print(pares.groupby('departamento').size().to_string())
    res=resumen(pares)
    print(res.round(3).to_string(index=False))
    args.salida.mkdir(exist_ok=True,parents=True)
    pares.to_csv(args.salida/'pares.csv',index=False)
    res.to_csv(args.salida/'resumen.csv',index=False)
    # En una campaña sin pares también comprobamos el panel ampliado con
    # efectos fijos. Es una sensibilidad de cobertura, no el contraste principal.
    anos_pares=set(pd.to_datetime(pares.fecha).dt.year)
    anos_con_eventos=set(df.loc[df.episodio,'date'].dt.year)
    if len(pares)<30 or len(anos_pares)<6 or (anos_con_eventos-anos_pares):
        fe=efectos_fijos(df)
        print(fe.round(3).to_string(index=False))
        fe.to_csv(args.salida/'efectos_fijos.csv',index=False)
