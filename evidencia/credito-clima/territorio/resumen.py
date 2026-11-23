from pathlib import Path
import pandas as pd
import numpy as np
ROOT=Path(__file__).resolve().parent
d=pd.read_csv(ROOT/'decisiones_territoriales.csv')
p=d[d.method=='hibrido'].merge(d[d.method=='boost'],on='date',suffixes=('_base','_ml'))
p['year']=p.date.str[:4].astype(int)
p['inc']=p.cap_ml-p.cap_base
p['diferente']=[set(s.split(' | '))!=set(t.split(' | ')) for s,t in zip(p.selected_ml,p.selected_base)]
for period,f in [('2016-20',p.year.between(2016,2020)),('2021-23',p.year.between(2021,2023)),('2016-23',p.year.between(2016,2023))]:
    q=p[f]; a=q.groupby('year')[['cap_base','cap_ml','hits_base','hits_ml','total_base','inc','diferente']].sum()
    print(period, 'base/ml',q.cap_base.sum()/q.total_base.sum(),q.cap_ml.sum()/q.total_base.sum(), 'W/T/L',int(sum(q.inc>0)),int(sum(q.inc==0)),int(sum(q.inc<0)),'different',q.diferente.sum())
    print(a.to_string())
    rng=np.random.default_rng(8271); idx=rng.integers(len(a),size=(50000,len(a)))
    ratios=100*a.inc.to_numpy()[idx].sum(1)/a.total_base.to_numpy()[idx].sum(1)
    print('percentil bootstrap pp',np.quantile(ratios[np.isfinite(ratios)],[.025,.975]))
    print('inclusión de todas las temporadas menos una',[(y,round(100*(a.inc.sum()-r.inc)/(a.total_base.sum()-r.total_base),2)) for y,r in a.iterrows()])
print(p[(p.year>=2021)&p.diferente][['date','selected_base','selected_ml','observed_base','observed_ml','inc']].to_string(index=False))
