"""BRAC 2016. La unidad de selección es la agencia. Usar sólo encuestas reales."""
import hashlib
import argparse
from pathlib import Path
from zipfile import ZipFile
import numpy as np
import pandas as pd

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("zip", type=Path)
parser.add_argument("out", type=Path)
args = parser.parse_args()
z = ZipFile(args.zip)
def read(name):
    return pd.read_csv(z.open('replication/data/'+name+'.csv'),low_memory=False)

b=read('baseline').copy()
e=read('endline_1').copy()
land=['land_aman_own','land_aman_rent','land_aman_share']
b['preplanted']=(b[land].apply(pd.to_numeric,errors='coerce').sum(axis=1)>0).astype(float)
b['exposed']=(b.floodingbeen_flooded=='yes').astype(float)
b['history']=b[[f'flooded_{i}' for i in range(2010,2016)]].astype('boolean').fillna(False).sum(axis=1)/6
b['livestock']=(b.asset2_cows>0).astype(float)
b['multi_loan']=(b.borrownum_bor_loans>1).astype(float)
e['planted']=(e[land].apply(pd.to_numeric,errors='coerce').sum(axis=1)>0).astype(float)
features=['preplanted','exposed','history','livestock','multi_loan']
b=b.rename(columns={'basicvo_id':'vo_id','basicbrac_id':'brac_id'})
keys=['hchyid','vo_id','brac_id']
e=e[e.type_borrower.isin(['type1','type1_back'])]
b=b[b.basictype_borrower.isin(['type1','type1_back'])]
full=b.groupby('hchyid')[features].mean()
d=e[keys+['planted','treat_branch']].merge(b[keys+['preplanted']],on=keys,validate='1:1')
d['change']=d.planted-d.preplanted
branch=d.groupby('hchyid').agg(change=('change','mean'),arm=('treat_branch','first'),n=('change','size'),arms=('treat_branch','nunique')).join(full,how='inner')
assert branch.arms.max()==1
branch['fold']=[int(hashlib.sha256(f'Vigia-BRAC-2016-{i}'.encode()).hexdigest()[:8],16)%2 for i in branch.index]
train=branch[branch.fold==0].copy(); test=branch[branch.fold==1].copy()
mu=train[features].mean(); std=train[features].std().replace(0,1)
def X(df):
    return np.column_stack([np.ones(len(df)), ((df[features]-mu)/std).to_numpy(dtype=float)])
pred=[]
for arm in [0,1]:
    arm_df=train[train.arm==arm]
    x,y=X(arm_df),arm_df.change.to_numpy()
    # Contracción fuerte fijada de antemano, sin sintonía en evaluación.
    beta=np.linalg.solve(x.T@x+np.diag([0]+[10]*len(features)),x.T@y)
    pred.append(X(test)@beta)
test['aprendizaje']=pred[1]-pred[0]
test['analista']=test.history + .000001 * test.preplanted
t=test.arm.to_numpy();y=test.change.to_numpy()
test['efecto']=pred[1]-pred[0]+2*t*(y-pred[1])-2*(1-t)*(y-pred[0])
print('base',len(b),'follow',len(d),'train',len(train),train.arm.value_counts().to_dict(),'test',len(test),test.arm.value_counts().to_dict(),'test participants',test.n.sum())
k=len(test)//2
for m in ['aprendizaje','analista']:
    chosen=test.sort_values(m,ascending=False,kind='stable').head(k).index
    test['sel_'+m]=test.index.isin(chosen).astype(int)
    v=test.loc[chosen]
    print('metodo',m,k,v.arm.value_counts().to_dict(),'efecto ITT sobre sembrar x100 activos',round(100*v.efecto.mean(),3),'diff medias',v.groupby('arm').change.mean().diff().iloc[-1])
delta=((test.sel_aprendizaje-test.sel_analista)*test.efecto).to_numpy()
rng=np.random.default_rng(774)
boot=rng.choice(delta,(5000,len(test)),replace=True).mean(axis=1)*len(test)/k
print('overlap',(test.sel_aprendizaje*test.sel_analista).sum(),'N diferentes cada brazo',k-(test.sel_aprendizaje*test.sel_analista).sum())
print('delta pp por agencia seleccionada',100*delta.sum()/k,'bootstrap aproximado de agencias IC95',100*np.percentile(boot,[2.5,97.5]),'homogeneo todas en test',100*test.efecto.mean())
args.out.mkdir(parents=True, exist_ok=True)
test[['n', 'sel_aprendizaje', 'sel_analista', 'efecto']].to_csv(args.out/'siembra_por_agencia.csv')
