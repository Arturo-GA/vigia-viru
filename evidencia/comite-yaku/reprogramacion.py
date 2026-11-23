"""Evaluación retrospectiva de solicitudes de revisión con el mismo cupo."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

END = "2023-03-31"
TEST_CUTS = ["2020-09-30", "2021-03-31", "2021-09-30", "2022-03-31", "2022-09-30", END]

def read_credit_file(archive):
    static = {"Monto", "ScoreOriginacionMicro", "Score_Sobreendeudamiento", "SegmentoCartera",
              "IdOficinaDesembolso", "CodigoProductoEspecifico", "FechaOtorgamiento", "FechaCancelacion",
              "TasaEfectiva", "ApoyoGobierno"}
    def keep(name):
        return name in static or (name.startswith("DiasVencido_") and name.endswith("FM"))
    df = pd.read_csv(archive, sep=";", usecols=keep, encoding="utf-8-sig", na_values="NULL", low_memory=False)
    dates = ["FechaCancelacion", "FechaOtorgamiento"]
    for name in dates:
        df[name] = pd.to_datetime(df[name], format="mixed", errors="coerce").dt.normalize()
    for name in df.columns.difference(dates):
        df[name] = pd.to_numeric(df[name], errors="coerce")
    assert len(df) == 367346
    return df

def cohort(d,t):
    t=pd.Timestamp(t)
    def md(offset):
        return t+pd.offsets.MonthEnd(offset)
    def col(u):
        return f"DiasVencido_{u:%Y%m}FM"
    at_risk = (
       d.FechaOtorgamiento.gt(md(-6)) & d.FechaOtorgamiento.le(t) &
       (d.FechaCancelacion.isna() | d.FechaCancelacion.gt(t)) &
       d[col(t)].eq(0) & d.Monto.gt(0) & d.ApoyoGobierno.eq(0)
    )
    df=d.loc[at_risk].copy()
    h=pd.DataFrame({i:df[col(md(i))].where(df.FechaOtorgamiento.le(md(i))) for i in range(-5,1)})
    f=pd.DataFrame({i:df[col(md(i))].where(df.FechaCancelacion.isna() | df.FechaCancelacion.dt.normalize().ge(md(i))) for i in range(1,7)})
    expected=pd.DataFrame({i:(df.FechaCancelacion.isna() | df.FechaCancelacion.dt.normalize().ge(md(i))) for i in range(1,7)})
    # Acierto requiere mora observada. Un expediente sin evento solo se puntúa con serie verificable.
    known=(~(expected & f.isna())).all(axis=1)
    outcome=f.max(axis=1).gt(120)
    q=pd.DataFrame(index=df.index)
    q["cut"]=t
    q["valor"]=df.Monto
    q["logmonto"]=np.log1p(df.Monto)
    q["plazo_exposicion"]=(t-df.FechaOtorgamiento).dt.days
    q["tasa"]=df.TasaEfectiva
    q["scoreor"]=df.ScoreOriginacionMicro.clip(lower=-1)
    q["scoresobre"]=df.Score_Sobreendeudamiento.clip(lower=-1)
    q["maxprev"]=h.max(axis=1).clip(0,180)
    q["previo"]=h[-1].fillna(-1).clip(-1,180)
    q["nmedido"]=h.notna().sum(axis=1)
    q["p_atraso"]=(h>0).sum(axis=1)/q.nmedido
    q["p30"]=(h>=30).sum(axis=1)/q.nmedido
    q["media"]=h.mean(axis=1).clip(0,180)
    q["segmento"]=df.SegmentoCartera
    q["oficina"]=df.IdOficinaDesembolso
    q["sector"]=df.CodigoProductoEspecifico
    q["y"]=outcome
    q["verificable"]=known | outcome
    print(str(t.date()),len(q),q.verificable.sum(),round(q.verificable.mean(),3),int(outcome.sum()))
    return q

def fit(tr,te):
    # Estimación suavizada por segmento/actividad/oficina que un analista puede generar como una tabla dinámica.
    tr=tr.copy(); te=te.copy()
    coef=40
    # Una operación conserva su grupo aunque cambie el conjunto de elegibles.
    folds=(pd.util.hash_pandas_object(tr.index, index=False).to_numpy() % 5).astype(int)
    for nm in ["segmento","oficina","sector"]:
        stats=tr.groupby(nm).y.agg(["sum","count"])
        te[nm+"_tasa"]=te[nm].map((stats["sum"]+coef*tr.y.mean())/(stats["count"]+coef)).fillna(tr.y.mean())
        tr[nm+"_tasa"]=np.nan
        for fold in range(5):
            outer=tr.loc[folds!=fold]
            rate=outer.groupby(nm).y.agg(["sum","count"])
            tr.loc[folds==fold,nm+"_tasa"]=tr.loc[folds==fold,nm].map((rate["sum"]+coef*outer.y.mean())/(rate["count"]+coef)).fillna(outer.y.mean())
    cols=["logmonto","plazo_exposicion","tasa","scoreor","scoresobre","maxprev","previo","nmedido","p_atraso","p30","media","segmento_tasa","oficina_tasa","sector_tasa"]
    x=tr[cols].fillna(-1); xt=te[cols].fillna(-1)
    lineal=make_pipeline(StandardScaler(),LogisticRegression(max_iter=400,random_state=77))
    model=HistGradientBoostingClassifier(max_iter=100,max_leaf_nodes=12,min_samples_leaf=60,random_state=77,early_stopping=False)
    out=te.copy()
    out["monto"]=te.valor
    out["tabla"]=te.valor*(te.segmento_tasa+te.oficina_tasa+te.sector_tasa)/3
    out["lineal"]=te.valor*lineal.fit(x,tr.y).predict_proba(xt)[:,1]
    out["modelo"]=te.valor*model.fit(x,tr.y).predict_proba(xt)[:,1]
    return out

def stats(q,method,k):
    s=q.nlargest(k,method)
    return (round(float(s.loc[s.y,"valor"].sum()),2),int(s.y.sum()),round(float(s.valor.sum()),2),int((~s.verificable).sum()))

if __name__=="__main__":
    # Limitar a una hebra evita que máquinas con decenas de núcleos saturen el equipo.
    import threadpoolctl
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archivo", type=Path, help="Data011.zip extraído desde Data.zip en Zenodo 14890903.")
    parser.add_argument("--solo-mype", action="store_true", help="Segmentos 1 y 2 (tabla A23 de Noriega et al.).")
    args = parser.parse_args()
    with threadpoolctl.threadpool_limits(limits=2):
        df=read_credit_file(args.archivo)
        if args.solo_mype:
            df=df[df.SegmentoCartera.isin([1,2])]
        panel=pd.concat([cohort(df,t) for t in TEST_CUTS])
        assert panel.index.is_unique
        a,b=pd.Timestamp("2022-09-30"),pd.Timestamp(END)
        validation=fit(panel[(panel.cut<a)&panel.verificable],panel[panel.cut==a])
        methods=["monto","tabla","lineal","modelo"]
        for k in [50,100,250,500]:
            print("valid",k,{m:stats(validation,m,k) for m in methods})
        benchmark=max(methods[:-1],key=lambda m:stats(validation,m,100)[0])
        holdout=fit(panel[(panel.cut<b)&panel.verificable],panel[panel.cut==b])
        print("Best valid benchmark", benchmark)
        for k in [50,100,250,500]:
            print("marzo",k,{m:stats(holdout,m,k) for m in methods})
        for m in methods:
            s=holdout.nlargest(100,m)
            print(m,"initial exposed, unscorable",s.loc[~s.verificable,"valor"].sum())
