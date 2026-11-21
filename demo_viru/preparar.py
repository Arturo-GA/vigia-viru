"""Genera datos sintéticos y ajusta una regresión con cohortes independientes. Python estándar."""
import json
import math
import random
from pathlib import Path

from insumos import EFECTOS, MEDIDAS, MERCADOS, NOMBRES

DIST = Path(__file__).resolve().parent / "dist"

def cohortes(seed, n):
    rng = random.Random(seed)
    for _ in range(n):
        damage, days = rng.uniform(.05, .75), rng.uniform(0, 4)
        pd = .04 + .16 * damage + .01 * days
        impaired = sum(rng.random() < pd for _ in range(500))
        yield damage, days, impaired / 500 - .04

def entrenar():
    train = list(cohortes(24, 1500))
    aa = sum(a*a for a,b,y in train)
    ab = sum(a*b for a,b,y in train)
    bb = sum(b*b for a,b,y in train)
    ay = sum(a*y for a,b,y in train)
    by = sum(b*y for a,b,y in train)
    det = aa*bb - ab*ab
    w, v = [round(n / det, 2) for n in (ay*bb - by*ab, by*aa - ay*ab)]
    test = list(cohortes(83, 300))
    mean = sum(y for a,b,y in train) / len(train)
    mae = lambda f: round(100*sum(abs(f(a,b)-y) for a,b,y in test)/len(test), 2)
    return dict(merma=w, dias=v, mae=mae(lambda a,b:w*a+v*b), maeBase=mae(lambda a,b:mean),
                nTrain=len(train), nTest=len(test), personasPorCohorte=500)

def construir():
    rng = random.Random(2026)
    markets = []
    for ident, name, sector, historic, lon, lat, people, clients, balance, stock, q, pd, damage, days in MERCADOS:
        population = []
        weights = [rng.uniform(.65, 1.35) for _ in range(clients)]
        balances = [int(balance*w/sum(weights)/100)*100 for w in weights]
        balances[-1] += balance-sum(balances)
        for i, amount in enumerate(balances):
            angle = i*2.39996
            radius = .00018 + .00013*math.sqrt(i+1)
            population.append(dict(id=ident.upper()+"-"+str(i+1).zfill(2), giro=["Abarrotes","Frutas y verduras","Textiles","Artículos del hogar"][i%4],
                                   saldo=amount, lon=round(lon+radius*math.cos(angle),6),lat=round(lat+radius*math.sin(angle),6)))
        measures = []
        for key,(cost,remaining,closed) in MEDIDAS[ident].items():
            orders, contribution, investment = EFECTOS.get((ident,key), (0,0,0))
            measures.append(dict(id=key, nombre=NOMBRES[key], costo=cost, merma=remaining, dias=closed,
                                 compras=orders, financiado=50, meses=12, margen=5,
                                 aporte=contribution, inversion=investment))
        markets.append(dict(id=ident, nombre=name, sector=sector, puestos=historic, lon=lon, lat=lat, comerciantes=people,
                            clientes=population, saldo=balance, stock=stock, q=q, pd=pd, lgd=.50, merma=damage, dias=days,
                            medidas=measures))
    return dict(modelo=entrenar(), mercados=markets)

if __name__ == "__main__":
    data = construir()
    (DIST / "datos.js").write_text("window.VIGIA_DATA = "+json.dumps(data, ensure_ascii=False, indent=2)+";\n",encoding="utf-8")
    print(data["modelo"])
