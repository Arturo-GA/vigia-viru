"""Revisión anticipada de tres calendarios agrícolas. Evaluación retrospectiva nacional."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

HERE = Path(__file__).resolve().parent
MONTHS = "Ene Feb Mar Abr May Jun Jul Ago Sep Oct Nov Dic".split()

def panel():
    tables = []
    for path in sorted(HERE.glob("bcrp*.json")):
        raw = json.loads(path.read_bytes())
        columns = [s["name"].split(" - ")[-1] for s in raw["config"]["series"]]
        months = [pd.Period(f"{row['name'][-4:]}-{MONTHS.index(row['name'][:3])+1:02d}",freq="M") for row in raw["periods"]]
        tables.append(pd.DataFrame([row["values"] for row in raw["periods"]], index=months, columns=columns).apply(pd.to_numeric,errors="coerce"))
    prod = pd.concat(tables,axis=1)
    sst = pd.read_csv(HERE/"noaa_sstoi.txt",sep=r"\s+")
    weather = {(int(r.iloc[0]),int(r.iloc[1])):(r.iloc[3],r.iloc[9]) for _,r in sst.iterrows()}
    rows=[]
    for k,crop in enumerate(prod):
        series=prod[crop].to_numpy()
        for t in range(48,len(series)):
            date=prod.index[t]
            def expected(i):
                return np.median(series[max(i-60,i%12):i:12])
            def anomaly(i):
                return np.clip(np.log((series[i]+.1)/(expected(i)+.1)),-2,2)
            norm=expected(t)
            # Only compare crops with materially active harvests. All thresholds set using past data.
            if norm<5 or norm<.10*np.quantile(series[t-38:t-2],.95):
                continue
            climate=[weather[(m.year,m.month)] for m in (date-2,date-3,date-4,date-5,date-6,date-7)]
            rows.append(dict(date=str(date),year=date.year,crop=crop,month=date.month,nonlinear_crop=k,
                event=int(series[t]<.8*norm),tons=series[t],reference=norm,
                m1=anomaly(t-3),m2=anomaly(t-4),m3=anomaly(t-5),m6=np.mean([anomaly(t-i) for i in range(3,9)]),
                lastyear=anomaly(t-12),harvest=np.log1p(norm),slope=np.log((expected(t+1)+.1)/(norm+.1)),
                volatility=np.std(np.log((series[max(t-60,t%12):t:12]+.1)/(norm+.1))),
                sin=np.sin(date.month*np.pi/6),cos=np.cos(date.month*np.pi/6),
                coast=climate[0][0],pacific=climate[0][1],coast3=np.mean([s[0] for s in climate[:3]]),
                pacific3=np.mean([s[1] for s in climate[:3]]),coast6=np.mean([s[0] for s in climate]),
                pacific6=np.mean([s[1] for s in climate])))
    return pd.DataFrame(rows).sort_values(["date","crop"]).reset_index(drop=True)

def run(data):
    core="m1 m2 m3 m6 lastyear harvest slope volatility sin cos".split()
    climate="coast pacific coast3 pacific3 coast6 pacific6".split()
    cats=pd.get_dummies(data.crop,dtype=float)
    cal=pd.get_dummies(data.crop+"_"+data.month.astype(str),dtype=float)
    out=[]
    for year in range(2015,2026):
        # Freeze in December prior; exclude November and December past-year provisional outcomes.
        train=data.date < f"{year-1}-11"
        test=data.year==year
        if not test.any():continue
        result=data[test][["date","year","crop","tons","reference","event"]].copy()
        g=data[train].groupby(["crop","month"]).event.agg(["sum","count"])
        allrate=data[train].event.mean()
        result["season"]=[(g.loc[(r.crop,r.month),"sum"]+4*allrate)/(g.loc[(r.crop,r.month),"count"]+4) if (r.crop,r.month) in g.index else allrate for _,r in data[test].iterrows()]
        for wx in [False,True]:
            features=core+(climate if wx else [])
            interaction=[cats.mul(data[f],axis=0).add_prefix(f+"_") for f in ["m6","volatility"]+(["coast3","pacific3"] if wx else [])]
            linear=pd.concat([data[features],cats,cal,*interaction],axis=1)
            for c in [.02,.2]:
                lm=make_pipeline(StandardScaler(),LogisticRegression(C=c,max_iter=500))
                lm.fit(linear[train],data.loc[train,"event"])
                result[f"log{c}_{int(wx)}"]=lm.predict_proba(linear[test])[:,1]
            design=pd.concat([data[features],cats],axis=1)
            for leaves in [5,12]:
                model=HistGradientBoostingClassifier(max_leaf_nodes=leaves,max_iter=90,min_samples_leaf=35,
                    learning_rate=.055,l2_regularization=4,random_state=13,early_stopping=False)
                model.fit(design[train],data.loc[train,"event"])
                result[f"ml{leaves}_{int(wx)}"]=model.predict_proba(design[test])[:,1]
        out.append(result)
    return pd.concat(out)

def counts(data,k=3):
    methods=list(data.columns[6:])
    d={}
    for m in methods:
        picked=data.sort_values(["date",m,"crop"],ascending=[True,False,True]).groupby("date").head(k)
        d[m]=picked.groupby("year").event.sum()
    return pd.DataFrame(d)

if __name__=="__main__":
    with threadpool_limits(2):
        frame=panel()
        assert frame.notna().all().all()
        results=run(frame)
        results.to_csv(HERE/"predictions.csv",index=False)
        table=counts(results)
        print(table.to_string())
        val=table.loc[2015:2018].sum()
        print("validation",val.to_dict())
        print("holdout",table.loc[2019:].sum().to_dict())
        print("rows",frame.shape,results[results.year>=2019].shape,"events",results[results.year>=2019].event.sum())
