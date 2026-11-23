"""Evalúa selecciones congeladas contra registros administrativos de redes diferentes."""
import argparse
import csv
from datetime import date,datetime
import unicodedata
from pathlib import Path
import pandas as pd

ROOT=Path(__file__).resolve().parent


def norm(s):
    s=unicodedata.normalize('NFD',s.strip().upper())
    return ''.join(c for c in s if not unicodedata.combining(c))


def extract(provias,csv_mtc):
    data=[]
    for row in csv.DictReader(open(provias,encoding='utf8')):
        if row['tipo'] not in ('2','6','3','4'):continue
        day=date.fromisoformat(row['ocurrencia'])
        if day.year in (2024,2025) and day.month<=4:
            data.append(('Provías Descentralizado',str(day),row['dep'],row['prov'],row['dist'],row['id'],row['ruta'],row['causa']))
    for row in csv.DictReader(open(csv_mtc,encoding='cp1252'),delimiter=';'):
        day=datetime.strptime(row['FECHA_OCURRENCIA'],'%d/%m/%Y').date()
        if day.year!=2026 or day.month>4: continue
        if row['ESTADO_INICIAL'] not in ('RESTRINGIDO','INTERRUMPIDO') or not row['RED_AFECTADA'].startswith('PE'):continue
        if norm(row['FENOMENO'])!='PRECIPITACIONES PLUVIALES' and norm(row['EVENTO']) not in ('INUNDACION DE PLATAFORMA','HUAICO'):continue
        data.append(('MTC nacional',str(day),norm(row['DEPARTEMENTO']),norm(row['PROVINCIA']),norm(row['DISTRITO']),
            row['CODIGO_REPORTE'],row['RED_AFECTADA'],row['FENOMENO']+'; '+row['EVENTO']+'; '+row['ESTADO_INICIAL']))
    df=pd.DataFrame(data,columns=['fuente','fecha','dep','prov','dist','id','ruta','etiqueta'])
    df['date']=df.fecha.str[:7]
    universo=pd.read_csv(ROOT/'insumos.csv')[['date','dep','prov']]
    df.merge(universo,on=['date','dep','prov'],validate='many_to_one').to_csv(ROOT/'reportes.csv',index=False)


def evaluar():
    sel=pd.read_csv(ROOT/'seleccion.csv'); panel=pd.read_csv(ROOT/'insumos.csv')
    obs=pd.read_csv(ROOT/'reportes.csv').groupby(['date','dep','prov']).size().rename('reportes').reset_index()
    total=panel.merge(obs,on=['date','dep','prov']).groupby('date')['exposición'].sum()
    n=obs.groupby('date').size(); ident=['date','dep','prov']
    df=sel.merge(obs,how='left',on=ident,validate='many_to_one'); filas=[]
    for (mes,metodo),g in df.groupby(['date','metodo']):
        conreporte=g.dropna(subset='reportes'); filas.append(dict(date=mes,metodo=metodo,top3=' | '.join(g.prov),
            verificados=' | '.join(conreporte.prov),num_verificados=len(conreporte),num_provincias_registradas=n.get(mes,0),
            saldo_ubicaciones_verificadas=conreporte.saldo_miles.sum(),saldo_universo_verificado=total.get(mes,0)))
    detail=pd.DataFrame(filas);detail.to_csv(ROOT/'decision_verificada.csv',index=False)
    detail['year']=detail.date.str[:4]; agg=detail.groupby(['year','metodo']).sum(numeric_only=True)
    agg['porcentaje']=100*agg.saldo_ubicaciones_verificadas/agg.saldo_universo_verificado
    print(agg[['num_verificados','num_provincias_registradas','porcentaje']].to_string())


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--provias');parser.add_argument('--nacional');args=parser.parse_args()
    if args.provias and args.nacional:extract(args.provias,args.nacional)
    evaluar()
