from pathlib import Path
from zipfile import ZipFile
from io import BytesIO
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import Ridge
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

ROOT=Path(__file__).resolve().parent
def read(year,kind):
    with ZipFile(ROOT/f"{year}-{kind}.zip") as z:
        name=next(n for n in z.namelist() if n.lower().endswith((".csv",".dta",".sav")))
        stream=BytesIO(z.read(name))
        if name.lower().endswith(".sav"):
            import pyreadstat,tempfile
            with tempfile.NamedTemporaryFile(suffix=".sav",delete=False) as tmp:
                tmp.write(stream.read())
                path=Path(tmp.name)
            try:df,_=pyreadstat.read_sav(path)
            finally:path.unlink()
        elif name.lower().endswith(".dta"):
            df=pd.read_stata(stream,convert_categoricals=False)
        else:
            df=pd.read_csv(stream,encoding="latin1",low_memory=False)
    df.columns=df.columns.str.upper()
    return df

def collect(year):
    fin=read(year,"fin")
    loss=read(year,"loss")
    key=[x for x in ["CCDD","CONGLOMERADO","NSELUA","NSEGM","ID_PROD","UA"] if x in fin]
    factor="FACTOR_PRODUCTOR" if "FACTOR_PRODUCTOR" in fin else "FACTOR"
    for d in [fin,loss]:
        for k in key:d[k]=pd.to_numeric(d[k],errors="raise")
    fin=fin[(pd.to_numeric(fin.CODIGO,errors="coerce")==1)&(pd.to_numeric(fin.RESFIN,errors="coerce")==1)].copy()
    fin["benef"]=pd.to_numeric(fin.P905,errors="coerce")
    fin=fin[fin.benef.isin([1,2])].copy()
    fin[factor]=pd.to_numeric(fin[factor],errors="raise")
    assert len(fin)==len(fin.drop_duplicates(key)),(year,fin[fin.duplicated(key)].head())
    hazards=[f"P224E_{i}" for i in [1,2,4,5,6]]
    for h in hazards:loss[h]=pd.to_numeric(loss[h],errors="coerce").eq(1)
    hit=loss[loss[hazards].any(axis=1)].drop_duplicates(key)
    total=fin.merge(hit[key].assign(lost=True),on=key,how="left",validate="1:1")
    total["hits"]=total.lost.eq(True)*total[factor]
    total["gap"]=total.hits*(total.benef==2)
    total["unweighted_gap"]=(total.lost.eq(True)&total.benef.eq(2)).astype(int)
    total["dep"]=total.NOMBREDD.str.strip().str.upper().str.normalize("NFKD").str.encode("ascii",errors="ignore").str.decode("ascii")
    total["benef_all"]=(total.benef==1)*total[factor]
    total["joint_n"]=(total.lost.eq(True)&total.benef.eq(1)).astype(int)
    mat=total.groupby("dep").agg(pop=(factor,"sum"),hits=("hits","sum"),gap=("gap","sum"),n=("unweighted_gap","sum"),benef_all=("benef_all","sum"),joint_n=("joint_n","sum")).reset_index()
    return mat.assign(year=year)

def choose(rebuild=False):
    years=[2015,2016,2017,2018,2019,2022,2023,2024]
    if rebuild:
        stats=pd.concat([collect(y) for y in years],ignore_index=True)
        stats.to_csv(ROOT/"ena_departamentos.csv",index=False)
    else:
        stats=pd.read_csv(ROOT/"ena_departamentos.csv")
    bank=pd.read_csv(ROOT/"agencias_previas.csv").set_index(["anio","departamento"]).oficinas
    print(stats.groupby("year")[["hits","gap","n"]].sum().round(0))
    rows=[]
    for y in years[1:]:
        history=stats[stats.year<=y-3]
        for _,actual in stats[stats.year==y].iterrows():
            dep=actual.dep
            if (y-2,dep) not in bank.index:continue
            d=history[history.dep==dep].tail(3)
            if d.empty:continue
            p=d.iloc[-1]
            rows.append(dict(dep=dep,year=y,last=p.gap,avg=d.gap.mean(),hit=p.hits,
                pop=p["pop"],severity=d.hits.mean(),n=p.n,banks=bank.loc[(y-2,dep)],gap=actual.gap,number=actual.n))
    d=pd.DataFrame(rows)
    for c in ["last","avg","hit","pop","severity","n","banks"]:
        d["x_"+c]=np.log1p(d[c])
    X=d.filter(like="x_")
    out=[]
    for y in [2023,2024]:
        train=d.year<=y-3; test=d.year==y
        q=d[test].copy()
        reg=make_pipeline(StandardScaler(), Ridge(alpha=5)).fit(X[train],np.log1p(d.loc[train,"gap"]))
        rf=RandomForestRegressor(n_estimators=300,max_depth=3,min_samples_leaf=4,random_state=11,n_jobs=1)
        rf.fit(X[train],np.log1p(d.loc[train,"gap"]))
        q["ridge"]=reg.predict(X[test])
        q["rf"]=rf.predict(X[test])
        out.append(q)
    frame=pd.concat(out)
    frame.to_csv(ROOT/"decision.csv",index=False)
    for (y,g) in frame.groupby("year"):
        print(y,len(g),"dep")
        for m in ["last","avg","ridge","rf","gap"]:
            select=g.nlargest(3,m)
            print(m," / ".join(select.dep),round(select.gap.sum()),select.number.sum())
if __name__=="__main__":
    import sys
    with threadpool_limits(2):choose("--reconstruir" in sys.argv)
