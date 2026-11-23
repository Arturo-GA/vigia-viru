"""Reproduce el ensayo geográfico de Sen1Floods11. Requiere numpy y rasterio."""
import argparse
import csv
import hashlib
import json
from pathlib import Path

import numpy as np
import rasterio


def leer(carpeta, chip, capa):
    with rasterio.open(carpeta / f"{chip}_{capa}.tif") as imagen:
        return imagen.read()


def media_local(imagen):
    # Media 5 × 5. Ignorar píxeles sin radar, también en los límites.
    def suma(capa):
        borde = np.pad(capa, 2, mode="constant")
        integral = np.pad(borde.cumsum(0).cumsum(1), ((1,0),(1,0)))
        return integral[5:,5:]-integral[:-5,5:]-integral[5:,:-5]+integral[:-5,:-5]
    conocida = np.isfinite(imagen)
    return suma(np.where(conocida, imagen, 0))/np.maximum(1, suma(conocida.astype(int)))


def caracteristicas(rad):
    vv,vh = np.clip(rad.astype(float), -45, 5)
    mvv, mvh = media_local(vv), media_local(vh)
    textura = np.sqrt(np.maximum(media_local(vh*vh)-mvh*mvh, 0))
    return np.stack([vv,vh,mvv,mvh,textura,(mvv+15)*(mvh+22),textura*(mvh+22)],axis=-1)


def muestras(cache, chips):
    xs, ys = [], []
    for chip in chips:
        rad = leer(cache,chip,"S1Hand")
        ref = leer(cache,chip,"LabelHand")[0]
        jrc = leer(cache,chip,"JRCWaterHand")[0]
        valido = np.isfinite(rad).all(axis=0) & (ref >= 0) & (jrc == 0)
        inds = np.flatnonzero(valido)
        if len(inds):
            semilla = int(hashlib.sha256(chip.encode()).hexdigest()[:8],16)
            rng = np.random.default_rng(semilla)
            sel = rng.choice(inds,size=min(6000,len(inds)),replace=False)
            xs.append(caracteristicas(rad).reshape(-1,7)[sel])
            ys.append(ref.ravel()[sel] == 1)
    return np.concatenate(xs), np.concatenate(ys)


def iou(y,p):
    return (y & p).sum()/max(1,(y|p).sum())


def calibrar(x,y):
    # Regla fuerte de umbrales VV/VH. Puede elegir bandas crudas o promedios.
    mejor = (-1, None)
    for a,b in ((0,1),(2,3)):
        for tvv in [*range(-25,-7),float("inf")]:
            for tvh in [*range(-35,-14),float("inf")]:
                if tvv == tvh == float("inf"):
                    continue
                puntaje=iou(y,(x[:,a]<tvv)&(x[:,b]<tvh))
                if puntaje > mejor[0]:
                    mejor=(puntaje,(a,b,tvv,tvh))
    mu=x.mean(0)
    escala=np.maximum(x.std(0),1e-6)
    z=np.column_stack([np.ones(len(x)),(x-mu)/escala])
    beta=np.zeros(z.shape[1])
    penalty=np.diag([0]+[10]*(len(beta)-1))
    for _ in range(35):
        probs=1/(1+np.exp(-np.clip(z@beta,-30,30)))
        grad=z.T@(probs-y)+penalty@beta
        hess=z.T@((probs*(1-probs))[:,None]*z)+penalty
        paso=np.linalg.solve(hess,grad)
        beta-=paso
        if np.linalg.norm(paso) < 1e-7:
            break
    prob=1/(1+np.exp(-np.clip(z@beta,-30,30)))
    cortes=np.arange(.05,.951,.025)
    corte=float(max(cortes,key=lambda c:iou(y,prob>=c)))
    return mejor[1],mu,escala,beta,corte


def ejecutar(cache,destino):
    grupos=json.loads((cache/'muestra.json').read_text(encoding='utf-8'))
    x,y=muestras(cache,grupos['entrenamiento'])
    regla,mu,escala,beta,corte=calibrar(x,y)
    print("Entrenamiento:",len(y),"píxeles,",len(grupos['entrenamiento']),"recortes; regla (bandas, dB)",regla,"corte ML",corte)
    a,b,tvv,tvh=regla
    registros=[]
    abstenciones=[]
    resumen=[]
    for pais in ("Bolivia","Paraguay"):
        pais_filas=[]
        for chip in grupos[pais]:
            rad=leer(cache,chip,'S1Hand')
            otsu=leer(cache,chip,'S1OtsuLabelHand')[0]
            jrc=leer(cache,chip,'JRCWaterHand')[0]
            # Máscara observable para ordenar alternativas. Nunca leer la
            # máscara humana antes de fijar puntajes y dominio de decisión.
            valido=np.isfinite(rad).all(axis=0)&(jrc==0)&(otsu>=0)
            f=caracteristicas(rad)
            lineal=beta[0]+((f-mu)/escala)@beta[1:]
            pred={'otsu':otsu==1,'regla':(f[:,:,a]<tvv)&(f[:,:,b]<tvh),
                  'aprendizaje':lineal >= np.log(corte/(1-corte))}
            total=int(valido.sum())
            if total == 0:
                abstenciones.append({'pais':pais,'recorte':chip,'motivo':'Sin píxeles comunes observables'})
                continue
            fila={'pais':pais,'recorte':chip,'pixeles_comunes':total,'pixeles_total':int(valido.size)}
            with rasterio.open(cache / f"{chip}_S1Hand.tif") as imagen:
                assert imagen.crs.to_epsg() == 4326
                bounds=imagen.bounds
                fila['lat_centro']=round((bounds.bottom+bounds.top)/2,6)
                fila['lon_centro']=round((bounds.left+bounds.right)/2,6)
            for nombre,estimado in pred.items():
                fila[nombre]=float((estimado&valido).sum()/total)
            ref=leer(cache,chip,'LabelHand')[0]
            evaluable=valido&(ref>=0)
            agua=(ref==1)&evaluable
            n=int(evaluable.sum())
            assert n>0
            fila.update(pixeles_etiquetados=n, pixeles_agua=int(agua.sum()),
                        fraccion_observada=float(agua.sum()/n), limite_inferior=float(agua.sum()/total),
                        limite_superior=float((agua.sum()+total-n)/total))
            for nombre,estimado in pred.items():
                fila['tp_'+nombre]=int((estimado & agua).sum())
                fila['union_'+nombre]=int(((estimado | agua) & evaluable).sum())
            pais_filas.append(fila)
        registros.extend(pais_filas)
        for nombre in ('otsu','regla','aprendizaje','fraccion_observada'):
            por_prioridad=sorted(pais_filas,key=lambda r:(-r[nombre],r['recorte']))
            for k in range(1,min(5,len(por_prioridad))+1):
                sel=por_prioridad[:k]
                promedio=float(np.mean([r['fraccion_observada'] for r in sel]))
                resumen.append(dict(pais=pais,metodo=nombre,k=k,seleccion='|'.join(r['recorte'] for r in sel),
                                    fraccion_observada_media=promedio,pixeles_agua_confirmada=sum(r['pixeles_agua'] for r in sel),
                                    limite_inferior_medio=float(np.mean([r['limite_inferior'] for r in sel])),
                                    limite_superior_medio=float(np.mean([r['limite_superior'] for r in sel]))))
                if k==3:
                    print(pais,nombre,resumen[-1]['seleccion'],round(100*promedio,2),resumen[-1]['pixeles_agua_confirmada'])
            if nombre!='fraccion_observada':
                print("IoU píxeles",pais,nombre,sum(r['tp_'+nombre] for r in pais_filas)/sum(r['union_'+nombre] for r in pais_filas))
    for archivo,filas in (('recortes.csv',registros),('presupuestos.csv',resumen),('abstenciones.csv',abstenciones)):
        if not filas:
            continue
        with (destino/archivo).open('w',encoding='utf-8',newline='') as salida:
            writer=csv.DictWriter(salida,fieldnames=filas[0].keys())
            writer.writeheader()
            writer.writerows(filas)
    (destino/"muestra.json").write_text(json.dumps(grupos,indent=2),encoding='utf-8')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache",type=Path)
    parser.add_argument("--salida",type=Path,default=Path(__file__).resolve().parent)
    args=parser.parse_args()
    ejecutar(args.cache,args.salida)
