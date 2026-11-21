"""Genera insumos trazables con el simulador original, sin librerías de terceros."""
import json
import math
import random
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ORIGINAL = HERE.parent / "prueba_viru"
sys.path.insert(0, str(ORIGINAL))
import ensayo

MINUTES = 6
METHODS = ("district", "stock", "model")


def features(stock, route):
    return [1, stock / 5, max(stock - 1, 0) / 4, int(route == "si"), int(route == "desconocida")]


def probability(stock, route, weights):
    score = sum(x * w for x, w in zip(features(stock, route), weights))
    return 1 / (1 + math.exp(-score))


def cohort(seed, geo):
    shops = ensayo.cohort(seed, geo)
    facts = ensayo.evaluate(shops, ensayo.SCENARIOS[0], seed)
    clock = random.Random(f"ventana-operativa-v1/{seed}")
    return [dict(id=shop["id"], stock=shop["reserva_dias"], route=row["declaracion"],
                 tie=shop["orden"], deadline=clock.choice([18, 30, 42, 54, 72, 90]),
                 urgent=row["util"], days=row["dias_faltante_evitables"])
            for shop, row in zip(shops, facts)]


def train(geo):
    cells = Counter()
    for seed in range(800000, 801000):
        for row in cohort(seed, geo):
            cells[row["stock"], row["route"], row["urgent"]] += 1
    groups = [(features(stock, route), y, n) for (stock, route, y), n in cells.items()]
    size = sum(cells.values())
    weights = [0.] * 5
    for step in range(3200):
        gradient = [0.] * len(weights)
        for vector, label, count in groups:
            p = 1 / (1 + math.exp(-sum(x*w for x,w in zip(vector,weights))))
            for j, value in enumerate(vector):
                gradient[j] += count * (p-label) * value
        for j in range(len(weights)):
            weights[j] -= 1.8 * (gradient[j]/size + (.0004*weights[j] if j else 0))
    return weights


def run(rows, method, weights, budget=60):
    def priority(r):
        if method == "model":
            return -probability(r["stock"], r["route"], weights), r["tie"]
        return (r["stock"] if method == "stock" else 0), r["tie"]
    picked = []
    for r in sorted(rows, key=priority):
        finish = (len(picked)+1)*MINUTES
        if finish > budget:
            break
        if finish <= r["deadline"]:
            picked.append(r)
    return {"urgent":sum(r["urgent"] for r in picked),"days":sum(r["days"] for r in picked),
            "ids":[r["id"] for r in picked]}


def main():
    geo = ensayo.Corridor()
    w = train(geo)
    first = cohort(ensayo.SEED, geo)
    info = ensayo.read_csv(ORIGINAL/"resultados"/"negocios_30.csv")
    outcome = {}
    for r, src in zip(first, info):
        assert (r["id"], r["stock"], r["route"], r["urgent"], r["days"]) == (
            src["id"], int(src["reserva_dias"]), src["declaracion"], int(src["util"]), int(src["dias_faltante_evitables"]))
        r.update(district=src["distrito"], sector=src["rubro_simulado"], market=src["mercado_simulado"],
                 coord=[float(src["lon_acceso_ficticio"]),float(src["lat_acceso_ficticio"])])
        outcome[r["id"]] = {"urgent":r["urgent"],"days":r["days"]}
    check = {m:run(first,m,w) for m in METHODS}
    stats = {}
    holdout = [cohort(seed,geo) for seed in range(900000,900500)]
    for budget in [30,60,90]:
        totals = Counter()
        for sample in holdout:
            hits = {m:run(sample,m,w,budget)["urgent"] for m in METHODS}
            totals.update(hits)
            for other in ["district","stock"]:
                diff=hits["model"]-hits[other]
                totals[other+("Win" if diff>0 else "Loss" if diff<0 else "Tie")]+=1
        stats[budget]={k:v/len(holdout) for k,v in totals.items()}
    with (ORIGINAL/"datos"/"originales"/"panamericana_pe1n.geojson").open(encoding="utf8") as f:
        features_geo=json.load(f)["features"]
    roads=[]
    for f in features_geo:
        g=f["geometry"]
        roads.extend([g["coordinates"]] if g["type"]=="LineString" else g["coordinates"])
    dataset = {"cases":[{k:v for k,v in r.items() if k not in ("urgent","days")} for r in first],
               "outcomes":outcome,"weights":w,"benchmark":stats,"roads":roads,"bridge":geo.bridge,
               "reference":check}
    (HERE/"dist"/"datos.js").write_text("window.VIRU_DATA="+json.dumps(dataset,ensure_ascii=False,separators=(",",":"))+";\n", encoding="utf8")
    dist = HERE / "dist"
    html = (dist/"index.html").read_text(encoding="utf8")
    html = html.replace('<link rel="stylesheet" href="estilo.css">', '<style>'+ (dist/"estilo.css").read_text(encoding="utf8")+'</style>')
    for script in ["datos.js","app.js"]:
        html = html.replace(f'<script src="{script}" defer></script>', "")
        html = html.replace("</body>", "<script>"+(dist/script).read_text(encoding="utf8")+"</script></body>")
    (HERE.parent/"Demo_Viru.html").write_text(html, encoding="utf8")
    print(json.dumps({"primary":check,"holdout":stats,"weights":w},ensure_ascii=True))


if __name__=="__main__":
    main()
