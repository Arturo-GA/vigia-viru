from ensayo import HERE, counts
import numpy as np
import pandas as pd

d=pd.read_csv(HERE/"predictions.csv")
d=d[d.year>=2019].copy()
analyst="log0.02_1"
model="ml5_1"
for k in [1,3,5]:
    print("coverage",k,counts(d,k)[[analyst,model,"ml5_0"]].sum().to_dict())
order=lambda m: d.sort_values(["date",m,"crop"],ascending=[True,False,True]).groupby("date").head(3)
a=order(analyst)
b=order(model)
ain=set(a.index)
bin_=set(b.index)
print("shared",len(ain & bin_),"unique each",len(ain-bin_),"events only analyst", d.loc[sorted(ain-bin_)].event.sum(),"events only ml", d.loc[sorted(bin_-ain)].event.sum())
print("differ months",sum(set(g.index)!=set(a[a.date==date].index) for date,g in b.groupby("date")))
print("examples ML")
print(d.loc[sorted(bin_-ain)].query("event==1")[["date","crop","tons","reference"]].head(6).to_string(index=False))
print("examples analyst")
print(d.loc[sorted(ain-bin_)].query("event==1")[["date","crop","tons","reference"]].head(6).to_string(index=False))
diff=counts(d)[model]-counts(d)[analyst]
gen=np.random.default_rng(2026)
print("year differences",diff.to_dict(),"pooled 95% percentile whole years",np.quantile(gen.choice(diff.to_numpy(),(30000,len(diff)),replace=True).sum(axis=1),[.025,.975]))
