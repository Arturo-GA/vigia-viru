"""Ensayo temporal de diez inspecciones de sectores con historial observado en Provías."""
import argparse
import hashlib
import json
import re
import unicodedata
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits


FEATURES = ["n_total", "n_hidro", "n_anio", "n_90", "n_30", "n_temp", "n_cercano",
            "n_cerc_hidro", "densidad_ruta", "densidad_hidro", "tasa_ruta", "actividad_ruta",
            "frescura", "edad", "expedientes", "lluvias", "estacional_sen", "estacional_cos"]
RULES = ["recurrencia", "reciente", "vecinos", "combinada"]
MODELS = ["logistica", "arboles"]
REGIONS = {"AP":"APURIMAC","CU":"CUSCO","MO":"MOQUEGUA","TA":"TACNA","TU":"TUMBES",
           "MD":"MADRE DE DIOS","AR":"AREQUIPA","HV":"HUANCAVELICA","AY":"AYACUCHO",
           "ICA":"ICA","PA":"PASCO","JU":"JUNIN","CA":"CAJAMARCA","LIB":"LA LIBERTAD",
           "PU":"PUNO","HU":"HUANUCO"}


def place(name):
    return " ".join("".join(c for c in unicodedata.normalize("NFKD", str(name).upper())
                            if not unicodedata.combining(c)).split())


def read_records(path):
    records = []
    for feature in json.loads(path.read_text(encoding="utf8"))["features"]:
        raw = feature["attributes"]
        location = re.fullmatch(r"\s*(\d{1,4})\s*[+\-]\s*(\d{1,4})(?:[,.]\d+)?\s*", raw["PROGRESIVA_INICIAL"])
        if not location or raw["FECHA_OCURRENCIA"] is None or raw["FECHA_REPORTE"] is None:
            continue
        km = int(location[1]) + int(location[2]) / 1000
        records.append((raw["COD_RUTA"].strip().upper(), int(km // 5), raw["PROVINCIA"],
                        raw["DEPARTAMENTO"], raw["CLASE"], str(raw["TIPO"]), raw["FECHA_OCURRENCIA"],
                        raw["FECHA_REPORTE"], raw["OBJECTID"]))
    df = pd.DataFrame(records, columns=["ruta","sector","provincia","region","clase","tipo","fecha","reporte","id"])
    for name in ("fecha", "reporte"):
        df[name] = pd.to_datetime(df[name], unit="ms").dt.normalize()
    df["se_conoce"] = df[["fecha", "reporte"]].max(axis=1)
    df["hidro"] = df.clase.eq("EV") & df.tipo.isin(["3", "4", "8"])
    df["fisico"] = df.hidro | (df.clase.eq("EV") & df.tipo.isin(["1","2","6"]))
    df["proyecto"] = df.ruta + ":" + df.sector.astype(str)
    return df


def design_frame(data, start, end):
    rows = []
    counts = []
    for day in pd.date_range(start, end, freq="MS"):
        next_month = day + pd.offsets.MonthBegin()
        past = data[data.se_conoce <= day - pd.Timedelta(days=7)].copy()
        past["dias"] = (day - past.fecha).dt.days
        seasonal_lag = (past.fecha.dt.month - day.month).abs()
        past["temporada"] = np.minimum(seasonal_lag,12-seasonal_lag) <= 1
        after = data[(data.fecha >= day) & (data.fecha < next_month)]
        key = ["ruta","sector"]
        grouped = after.groupby(key)
        labels = grouped[["hidro","fisico"]].max().to_dict("index")
        earliest = {kind: after[after[kind]].groupby(key).se_conoce.min().to_dict()
                    for kind in ("hidro","fisico")}
        counts.append(dict(fecha=day, total_hidro=after[after.hidro].proyecto.nunique(),
                           total_fisico=after[after.fisico].proyecto.nunique()))
        for road, history in past.groupby("ruta"):
            sector = history.sector.to_numpy()
            age = history.dias.to_numpy()
            primary = history.hidro.to_numpy()
            physical = history.fisico.to_numpy()
            seasonal = history.temporada.to_numpy()
            span = history.sector.nunique()
            for block in np.unique(sector):
                here = sector == block
                close = np.abs(sector - block) == 1
                n = (here & physical).sum()
                n_h = (here & primary).sum()
                recent = (here & physical & (age <= 365)).sum()
                neighbors = (close & physical & (age <= 365)).sum()
                n_temp = (here & physical & seasonal).sum()
                near_h = (close & primary & (age <= 365)).sum()
                local_days = age[here].min()
                loc = history.loc[here,["region","provincia"]].value_counts().index[0]
                row = dict(fecha=day, ruta=road, sector=block, provincia=loc[1],
                           region=loc[0], n_total=n,n_hidro=n_h, n_anio=recent,
                           n_90=(here & physical & (age <= 90)).sum(),n_30=(here & physical & (age <= 30)).sum(),
                           n_temp=n_temp, n_cercano=neighbors,n_cerc_hidro=near_h,
                           densidad_ruta=(physical & (age<=365)).sum()/span,
                           densidad_hidro=(primary & (age<=365)).sum()/span, tasa_ruta=(primary.sum()+1)/(physical.sum()+5),
                           actividad_ruta=(physical & (age<=30)).sum()/span,frescura=1/(1+local_days/90),
                           edad=age[here].max()/365, expedientes=here.sum(), lluvias=int(day.month<=4),
                           estacional_sen=np.sin(2*np.pi*day.month/12),estacional_cos=np.cos(2*np.pi*day.month/12))
                outcome = labels.get((road,block),{})
                for kind in ["hidro","fisico"]:
                    row[kind] = int(outcome.get(kind,False))
                    row["alta_"+kind] = earliest[kind].get((road,block), pd.NaT)
                rows.append(row)
    return pd.DataFrame(rows),pd.DataFrame(counts)


def score(panel, outcome):
    frames = []
    for year in range(2023,2027):
        cutoff = pd.Timestamp(year,1,1) - pd.Timedelta(days=7)
        train = panel[(panel.fecha < pd.Timestamp(year-1,12,1))].copy()
        test = panel[panel.fecha.dt.year.eq(year)].copy()
        if test.empty:
            continue
        y = train[outcome].eq(1) & train["alta_"+outcome].le(cutoff)
        models = {"logistica":make_pipeline(StandardScaler(), LogisticRegression(C=.35,max_iter=1800)),
                  "arboles":HistGradientBoostingClassifier(max_iter=65,max_leaf_nodes=5,min_samples_leaf=30,
                                 l2_regularization=8,learning_rate=.055,early_stopping=False,random_state=743)}
        for name,algo in models.items():
            algo.fit(train[FEATURES], y)
            test[name] = algo.predict_proba(test[FEATURES])[:,1]
        if outcome=="hidro":
            local = test.n_hidro + .2*test.n_total
            nearby = test.n_cerc_hidro + .2*test.n_cercano
            intensity = test.densidad_hidro + .2*test.densidad_ruta
        else:
            local = test.n_total
            nearby = test.n_cercano
            intensity = test.densidad_ruta
        test["recurrencia"] = local
        test["reciente"] = local*.25+test.n_anio*.6+test.n_90+.2*test.frescura
        test["vecinos"] = .5*local+.6*nearby+intensity
        test["combinada"] = .35*local+.3*test.n_anio+.3*nearby+.3*intensity+.4*test.n_temp+.5*test.n_90
        frames.append(test)
    return pd.concat(frames,ignore_index=True)


def ranked(rows, method):
    return rows.sort_values([method,"ruta","sector"],ascending=[False,True,True],kind="stable").head(10)


def evaluate(frame, outcome, universe):
    methods = MODELS + RULES
    development = frame[frame.fecha.dt.year.eq(2023)]
    hits={name: sum(ranked(part,name)[outcome].sum() for _,part in development.groupby("fecha")) for name in methods}
    best_rule=max(RULES,key=hits.get)
    best_model=max(MODELS,key=hits.get)
    print(outcome, universe, "desarrollo", hits, "principales",best_rule,best_model)
    decisions = []
    for day,part in frame.groupby("fecha"):
        alternatives={name:ranked(part,name) for name in methods}
        first=alternatives[best_rule].head(9)
        last=part.loc[~part.index.isin(first.index)]
        alternatives["nueve_mas_modelo"]=pd.concat([first,ranked(last,best_model).head(1)])
        for name, selected in alternatives.items():
            for position, row in enumerate(selected.itertuples(),1):
                decisions.append(dict(universo=universe,fecha=day,metodo=name,destino=outcome,puesto=position,
                    principal=name in [best_rule,best_model],ruta=row.ruta,km_desde=row.sector*5,
                    provincia=row.provincia,acierto=getattr(row,outcome),disponibles=len(part),positivos=part[outcome].sum()))
    return pd.DataFrame(decisions)


def main():
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("provias",type=Path)
    arg.add_argument("sbs",type=Path)
    arg.add_argument("salida",type=Path)
    args=arg.parse_args()
    args.salida.mkdir(parents=True,exist_ok=True)
    data=read_records(args.provias)
    end=data.fecha.max().to_period("M").start_time-pd.offsets.MonthBegin()
    panel,raw_totals=design_frame(data,"2021-01-01",end)
    sbs=pd.read_csv(args.sbs)
    offices={(int(r.anio),place(r.departamento),place(r.provincia)) for r in sbs.itertuples() if r.creditos_miles_soles>0}
    with threadpool_limits(limits=1):
        results=[]
        for outcome in ["hidro","fisico"]:
            scored=score(panel,outcome)
            results.append(evaluate(scored,outcome,"registro"))
            present=[(t.year-1,REGIONS[r],place(p)) in offices for t,r,p in zip(scored.fecha,scored.region,scored.provincia)]
            results.append(evaluate(scored[present],outcome,"provincia_con_oficina"))
    log=pd.concat(results,ignore_index=True)
    log.to_csv(args.salida/"selecciones.csv.gz",index=False,compression={"method":"gzip","mtime":0})
    groups=["universo","destino","principal","metodo",log.fecha.dt.year.rename("anio")]
    summary=log.groupby(groups).acierto.agg(["sum","count"]).reset_index()
    summary.to_csv(args.salida/"aciertos.csv",index=False)
    print(summary[summary.principal].to_string(index=False))
    raw_totals.to_csv(args.salida/"cobertura.csv",index=False)
    print("input",hashlib.sha256(args.provias.read_bytes()).hexdigest(),len(data),"ultimo",end)


if __name__=="__main__":
    main()
