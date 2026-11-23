"""Valida pronósticos horarios de Puente Ñácara con documentos de SENAMHI."""
import argparse
import csv
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
import hashlib
import math
from pathlib import Path
import re
from statistics import mean
from urllib.request import urlopen

import numpy as np

ROOT = Path(__file__).resolve().parent
URL = 'https://www.senamhi.gob.pe/load/file/03525SENA-{}.pdf'
def escribir(path, filas):
    with path.open('w', encoding='utf-8', newline='') as out:
        writer = csv.DictWriter(out, fieldnames=list(filas[0]), lineterminator='\n')
        writer.writeheader()
        writer.writerows(filas)

def extraer(carpeta, descargar):
    from pypdf import PdfReader
    dig = r'\d+(?:\.\d+)?'
    ts = r'\d{1,2}/\d{1,2}/\d{4}\s+\d\d:\d\d'
    patron = re.compile(fr'({ts})\s+({dig})(?:\s*\[\s*({dig})\s*-\s*({dig})\s*\])?')
    fuentes, emisiones = [], []
    observaciones = defaultdict(list)
    def leer(i):
        p = carpeta/f'03525SENA-{i}.pdf'
        if descargar and not p.exists():
            with urlopen(URL.format(i), timeout=40) as respuesta:
                datos = respuesta.read()
            if not datos.startswith(b'%PDF'):
                raise ValueError(f'Formato inesperado en {URL.format(i)}')
            p.write_bytes(datos)
        doc = PdfReader(p)
        fecha = doc.metadata.creation_date if doc.metadata else None
        raw = '\n'.join(page.extract_text() or '' for page in doc.pages)
        return i, hashlib.sha256(p.read_bytes()).hexdigest(), fecha, raw

    with ThreadPoolExecutor(max_workers=4) as pool:
        for i, sha, fecha, raw in pool.map(leer,range(1,171)):
            serie, proyecciones = {}, {}
            if fecha and fecha.utcoffset() is not None:
                creacion = fecha.astimezone(timezone(timedelta(hours=-5))).replace(tzinfo=None)
                for hora_texto, valor, bajo, alto in patron.findall(raw):
                    instante = datetime.strptime(' '.join(hora_texto.split()),'%d/%m/%Y %H:%M')
                    if bajo:
                        proyecciones[instante] = float(valor)
                    elif instante <= creacion:
                        serie[instante] = float(valor)
                for tiempo, observado in serie.items():
                    observaciones[tiempo].append((creacion, i, observado))
            else:
                creacion = None
            usable = bool(creacion and len(serie)==5 and len(proyecciones)==10)
            estado = 'completo' if usable else 'sin_fecha_o_zona' if creacion is None else 'tabla_incompleta'
            fuentes.append(dict(id=i, url=URL.format(i), sha256=sha,creacion=creacion or '',observaciones=len(serie),pronosticos=len(proyecciones),estado=estado))
            if usable:
                emisiones.append((i,creacion,sorted(serie.items()),proyecciones))

    filas=[]
    for i,creacion,serie,proyecciones in emisiones:
        horarios = {hora.hour:q for hora,q in serie}
        for objetivo,oficial in sorted(proyecciones.items()):
            horas = (objetivo-creacion).total_seconds()/3600
            if not 18 <= horas <= 72:
                continue
            posteriores=sorted(t for t in observaciones[objetivo] if t[0]>creacion and t[1]!=i)
            if not posteriores:
                continue
            validacion, otra, real = posteriores[0]
            filas.append(dict(boletin=i,creacion=creacion,objetivo=objetivo,horas=round(horas,6),boletin_verificacion=otra,fecha_verificacion=validacion,observado=real,senamhi=oficial,ultimo=serie[-1][1],penultimo=serie[-2][1],primero=serie[0][1],media_5=mean(q for _,q in serie),ultima_misma_hora=horarios.get(objetivo.hour,serie[-1][1])))
    escribir(ROOT/'fuentes.csv',fuentes)
    escribir(ROOT/'pares.csv',sorted(filas,key=lambda r:(r['creacion'],r['objetivo'])))

def evaluar():
    filas=list(csv.DictReader((ROOT/'pares.csv').open(encoding='utf-8')))
    # La verificación de las filas de entrenamiento también debe ser anterior al corte.
    train=[r for r in filas if r['creacion']<'2024' and r['fecha_verificacion']<'2024']
    test=[r for r in filas if '2024'<=r['creacion']<'2026']
    def caracteristicas(datos):
        vector=[]
        for r in datos:
            h=datetime.fromisoformat(r['objetivo']).hour
            cols=['senamhi','ultimo','penultimo','primero','media_5','ultima_misma_hora']
            vector.append([math.log1p(float(r[col])) for col in cols]+[math.sin(h*math.pi/12),math.cos(h*math.pi/12),float(r['horas'])/24])
        return np.array(vector)
    x=caracteristicas(train)
    centro,escala=x.mean(axis=0),x.std(axis=0)
    x=(x-centro)/escala
    y=np.log1p([float(r['observado']) for r in train])
    coef=np.linalg.solve(x.T@x+3*np.eye(x.shape[1]),x.T@(y-y.mean()))
    resumen=[]
    # Varias emisiones pueden predecir el mismo instante. Se audita además la última elegible.
    por_instante={r['objetivo']:r for r in sorted(test,key=lambda r:r['creacion'])}
    for periodo, datos in [('2024-2025',test),('2024',[r for r in test if r['creacion'][:4]=='2024']),('2025',[r for r in test if r['creacion'][:4]=='2025']),('2024-2025_unica',list(por_instante.values()))]:
        def valores(k):return np.array([float(r[k]) for r in datos])
        real,oficial,ultimo,hora=(valores(k) for k in ['observado','senamhi','ultimo','ultima_misma_hora'])
        ridge=np.expm1((caracteristicas(datos)-centro)/escala@coef+y.mean())
        preds={'SENAMHI':oficial,'persistencia':ultimo,'misma_hora':hora,'promedio_ultimo':(oficial+ultimo)/2,'promedio_misma_hora':(oficial+hora)/2,'ridge_log':ridge}
        for metodo,pred in preds.items():
            resumen.append(dict(periodo=periodo,metodo=metodo,pares=len(datos),emisiones=len({r['boletin'] for r in datos}),instantes=len({r['objetivo'] for r in datos}),MAE_m3s=round(abs(real-pred).mean(),3),observaciones_ge_690=int((real>=690).sum()),observaciones_ge_1100=int((real>=1100).sum())))
    escribir(ROOT/'resultados.csv',resumen)
    print('Entrenamiento',len(train),'pares. Prueba',len(test),'pares.',resumen[0],resumen[5])

if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('--pdfs',type=Path,help='Lee los 170 PDF oficiales de esta carpeta y regenera las dos trazas.')
    args.add_argument('--descargar',action='store_true',help='Descarga solo los PDF que falten en --pdfs.')
    cfg=args.parse_args()
    if cfg.descargar and cfg.pdfs is None:args.error('--descargar requiere --pdfs')
    if cfg.pdfs:
        cfg.pdfs.mkdir(parents=True,exist_ok=True)
        extraer(cfg.pdfs,cfg.descargar)
    evaluar()
