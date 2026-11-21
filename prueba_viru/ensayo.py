"""Ensayo reproducible. Solo requiere la biblioteca estándar de Python 3.10+."""
import csv
import json
import math
import random
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean

BASE = Path(__file__).resolve().parent
DATA = BASE / "datos"
RAW = DATA / "originales"
OUT = BASE / "resultados"
SEED = 20170314
N = 2000
K = 10
METHODS = ("A_distrito", "B_inventario", "C_ruta")
DISTRICTS = {"CH":"CHAO", "VI":"VIRU", "TR":"TRUJILLO"}


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def save_csv(name, rows):
    with (OUT / name).open("w", encoding="utf-8-sig", newline="") as f:
        writer=csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)


class Corridor:
    def __init__(self):
        self.markets = {r["codigo"]:r for r in read_csv(DATA/"mercados_cenama_2016.csv")}
        bridges = json.loads((RAW/"puentes_viru.geojson").read_bytes())["features"]
        self.bridge = next(f["geometry"]["coordinates"] for f in bridges if f["properties"]["NombrePuen"]=="VIRU")
        bx, by = self.bridge
        coords = defaultdict(set)
        intersections=[]
        roads=json.loads((RAW/"panamericana_pe1n.geojson").read_bytes())["features"]
        for road in roads:
            assert road["properties"]["cCodRuta"]=="PE-1N"
            geom=road["geometry"]
            paths=[geom["coordinates"]] if geom["type"]=="LineString" else geom["coordinates"]
            for path in paths:
                for (x1,y1),(x2,y2) in zip(path,path[1:]):
                    if min(y1,y2)<=by<max(y1,y2):
                        intersections.append(x1+(x2-x1)*(by-y1)/(y2-y1))
                for x,y in path:
                    if -79.09<=x<=-78.62 and -8.59<=y<=-8.04 and abs(y-by)>.005:
                        coords[road["properties"]["NOMBDIST"]].add((x,y))
        # Ambos sentidos del eje deben cruzar esta latitud junto al puente inventariado.
        assert intersections and all(abs(x-bx)<.001 for x in intersections)
        self.nodes={k:sorted(coords[v],key=lambda pt:(pt[1],pt[0])) for k,v in DISTRICTS.items()}
        self.dispatch={k:pts[len(pts)//2] for k,pts in self.nodes.items()}
        self.road_count=len(roads)


@dataclass(frozen=True)
class Scenario:
    name: str
    delay: int = 3
    error: float = .15
    missing: float = .10
    reroute: float = .30
    response: float = .60
    shuffle_route: bool = False


SCENARIOS=[
    Scenario("central"),
    Scenario("sin_cierre",delay=0),
    Scenario("demora_1_dia",delay=1),
    Scenario("demora_5_dias",delay=5),
    Scenario("desvio_70pct",reroute=.70),
    Scenario("ruta_perfecta",error=0,missing=0),
    Scenario("error_35pct",error=.35),
    Scenario("error_50pct",error=.50),
    Scenario("respuesta_30pct",response=.30),
    Scenario("placebo_rutas_barajadas",shuffle_route=True),
]


def cohort(seed, geo):
    attrs=random.Random(f"negocios/{seed}")
    declarations=random.Random(f"medicion/{seed}")
    logistics=random.Random(f"entregas/{seed}")
    order=random.Random(f"orden/{seed}")
    districts=list(DISTRICTS)*10
    attrs.shuffle(districts)
    cases=[]
    for position, area in enumerate(districts,1):
        location=attrs.choice(geo.nodes[area])
        market=area if attrs.random()<.5 else attrs.choice([s for s in DISTRICTS if s!=area])
        origin=geo.dispatch[market]
        via=(origin[1]-geo.bridge[1])*(location[1]-geo.bridge[1])<0
        cases.append({
            "id":f"V{position:02d}", "distrito":geo.markets[area]["distrito"],"eje":"PE-1N",
            "lon_acceso_ficticio":location[0],"lat_acceso_ficticio":location[1],
            "mercado_simulado":geo.markets[market]["mercado_inei_2016"],
            "lon_acceso_despacho_proxy":origin[0],"lat_acceso_despacho_proxy":origin[1],
            "rubro_simulado":attrs.choice(("Frutas","Abarrotes","Verduras","Lácteos","Panadería")),
            "entrega_programada":"2017-03-19","reserva_dias":attrs.randint(0,5),
            "cruce_escenario":int(via),"orden":order.random(),
            "u_falta":declarations.random(),"u_error":declarations.random(),
            "demora_base":logistics.choices([0,1,2],weights=[65,25,10])[0],
            "u_desvio":logistics.random(),"u_respuesta":logistics.random(),"dias_adelantables":logistics.randint(1,3)
        })
    return cases


def evaluate(cases,scenario,seed):
    observed=[]
    for c in cases:
        if c["u_falta"]<scenario.missing:
            observed.append(.5)
        else:
            observed.append(float(bool(c["cruce_escenario"]) != (c["u_error"]<scenario.error)))
    if scenario.shuffle_route:
        random.Random(f"placebo/{seed}").shuffle(observed)
    audited=[]
    for c,route in zip(cases,observed):
        added=scenario.delay if c["cruce_escenario"] and c["u_desvio"]>=scenario.reroute else 0
        late=c["demora_base"]+added
        recovered=c["dias_adelantables"] if c["u_respuesta"]<scenario.response else 0
        with_call=max(0,late-recovered)
        stock=c["reserva_dias"]
        affected=int(late>stock)
        useful=int(affected and with_call<=stock)
        audited.append({"id":c["id"],"declaracion":{0.:"no",.5:"desconocida",1.:"si"}[route],
                        "demora_sin_llamada":late,"demora_con_llamada":with_call,
                        "afectado":affected,"util":useful,"dias_faltante_evitables":max(0,late-stock)-max(0,with_call-stock),
                        "score_A":0,"score_B":-stock,"score_C":-stock+2*route,"orden":c["orden"]})
    return audited


def ranks(rows, tie=None):
    return [sorted(rows,key=lambda r:(-r["score_"+m[0]],r["orden"] if tie is None else tie[r["id"]]))
            for m in METHODS]


def metric(ordered):
    selection=ordered[:K]
    useful=sum(r["util"] for r in selection)
    return {"utiles":useful,"afectados_en_10":sum(r["afectado"] for r in selection),
            "llamadas_sin_rescate":K-useful,
            "utiles_omitidos":sum(r["util"] for r in ordered[K:]),
            "dias_faltante_evitados_simulados":sum(r["dias_faltante_evitables"] for r in selection)}


def perc(values, q):
    s=sorted(values)
    return s[math.floor(q*(len(s)-1))]


def main():
    OUT.mkdir(exist_ok=True)
    geo=Corridor()
    first=cohort(SEED,geo)
    actual=evaluate(first,SCENARIOS[0],SEED)
    rankings=ranks(actual)
    positions=[{r["id"]:p for p,r in enumerate(rank,1)} for rank in rankings]
    businesses=[]
    for c,r in zip(first,actual):
        public={k:v for k,v in c.items() if not k.startswith("u_") and k not in ("orden","demora_base","dias_adelantables")}
        businesses.append({**public,**{k:v for k,v in r.items() if k not in ("orden","id")},
                           **{"puesto_"+method[0]:pos[c["id"]] for method,pos in zip(METHODS,positions)}})
    save_csv("negocios_30.csv",businesses)
    save_csv("top10.csv",[{"puesto":p+1,**{f"{m}_{k}":rank[p][k] for m,rank in zip(METHODS,rankings)
                                          for k in ("id","util","afectado")}} for p in range(K)])
    save_csv("comparacion.csv",[{"metodo":m,**metric(rank)} for m,rank in zip(METHODS,rankings)])
    by_scenario=defaultdict(list)
    for i in range(N):
        seed=SEED+1+i
        cases=cohort(seed,geo)
        for scenario in SCENARIOS:
            data=evaluate(cases,scenario,seed)
            by_scenario[scenario.name].append([sum(r["util"] for r in rank[:K]) for rank in ranks(data)])
    stats=[]
    for scenario in SCENARIOS:
        result=by_scenario[scenario.name]
        delta=[c-b for _,b,c in result]
        draw=[sum(row["util"] for row in rank[:K]) for rank in ranks(evaluate(first,scenario,SEED))]
        stats.append({"escenario":scenario.name,**{k:v for k,v in vars(scenario).items() if k!="name"},
                      "cohortes":N,"A_fija":draw[0],"B_fija":draw[1],"C_fija":draw[2],
                      **{f"media_{m[0]}":round(mean(r[j] for r in result),4) for j,m in enumerate(METHODS)},
                      "media_C_menos_B":round(mean(delta),4),"p10_delta":perc(delta,.1),"p90_delta":perc(delta,.9),
                      "pct_C_gana":round(100*sum(x>0 for x in delta)/N,2),
                      "pct_C_empata":round(100*sum(x==0 for x in delta)/N,2),
                      "pct_C_pierde":round(100*sum(x<0 for x in delta)/N,2),
                      "pct_meta_dos":round(100*sum(x>=2 for x in delta)/N,2)})
    save_csv("sensibilidad.csv",stats)
    ties=[]
    for i in range(100):
        rng=random.Random(f"empate/{i}")
        order={r["id"]:rng.random() for r in actual}
        scores=[metric(rank)["utiles"] for rank in ranks(actual, order)]
        ties.append({"ensayo":i+1,"A":scores[0],"B":scores[1],"C":scores[2],"C_menos_B":scores[2]-scores[1]})
    save_csv("desempates_100.csv",ties)
    print("Recursos:",geo.road_count,"tramos y",len(geo.markets),"mercados.")
    print("Afectados y accionables de 30:",sum(r["afectado"] for r in actual),sum(r["util"] for r in actual))
    for m,rank in zip(METHODS,rankings):
        print(m,metric(rank),[r["id"] for r in rank[:K]])
    for s in stats:
        print(s["escenario"],[s[k] for k in ("media_A","media_B","media_C","media_C_menos_B","pct_meta_dos")])


if __name__=="__main__":
    main()
