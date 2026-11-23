"""Escribe la selección mensual sin utilizar ninguna etiqueta de la prueba externa."""
from pathlib import Path
import pandas as pd
from sklearn.ensemble import HistGradientBoostingClassifier
from threadpoolctl import threadpool_limits

ROOT = Path(__file__).resolve().parent
FEATURES = 'seasonal exact recent annual life e1 e3 regional regrecent sst1 sst34 wet ms mc'.split()


def variables(df):
    return pd.concat([df[FEATURES],pd.get_dummies(df.dep,dtype=float)],axis=1)


def ordenar():
    panel = pd.read_csv(ROOT.parent/'panel_territorial.csv.gz',float_precision='round_trip')
    tr = panel[panel.date<='2023-11']
    te = pd.read_csv(ROOT/'insumos.csv',float_precision='round_trip')
    model = HistGradientBoostingClassifier(max_iter=100,learning_rate=.07,l2_regularization=2,max_leaf_nodes=7,random_state=42)
    x = variables(tr)
    with threadpool_limits(limits=1):
        model.fit(x,tr.y)
        te['arboles'] = model.predict_proba(variables(te).reindex(columns=x.columns,fill_value=0))[:,1]*te['exposición']
    te['regla'] = (.55*te.seasonal+.25*te.recent+.20*te.annual)*te['exposición']
    te['estacional'] = te.seasonal*te['exposición']
    te['saldo'] = te['exposición']
    records = []
    for d,grupo in te.groupby('date'):
        for method in ['arboles','regla','estacional','saldo']:
            orden = grupo.sort_values([method,'dep','prov'],ascending=[False,True,True]).head(3)
            for i,r in enumerate(orden.itertuples(),1):
                records.append(dict(date=d,metodo=method,puesto=i,dep=r.dep,prov=r.prov,saldo_miles=r.exposición))
    pd.DataFrame(records).to_csv(ROOT/'seleccion.csv',index=False)


if __name__=='__main__': ordenar()
