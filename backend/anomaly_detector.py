"""Exploratory unsupervised anomaly ranking, independent of rule score."""
from collections import Counter
import numpy as np
from sklearn.ensemble import IsolationForest

def detect(rows):
    if len(rows)<20: return {'status':'insufficient_data','minimum_records':20,'records':len(rows),'cases':[]}
    counts=Counter(r['address'] for r in rows)
    features=[]
    for r in rows:
        area=r['activity_area']; missing=area is None
        features.append([r['licensed'], 0 if missing else area, int(missing), int(r['registry']=='unverified'), int(r['presence']=='unknown'), counts[r['address']]])
    x=np.asarray(features,dtype=float)
    model=IsolationForest(n_estimators=150, contamination=0.1, random_state=42,n_jobs=1)
    labels=model.fit_predict(x); scores=-model.score_samples(x)
    cases=[{'id':r['id'],'anomaly_score':round(float(s),6),'flagged':bool(l==-1)} for r,s,l in zip(rows,scores,labels)]
    cases.sort(key=lambda r:(-r['anomaly_score'],r['id']))
    return {'status':'completed','method':'IsolationForest','records':len(rows),'flagged':int(sum(labels==-1)),'contamination':0.1,'cases':cases,'limitations':'Fit and scored on the same synthetic batch; exploratory ranking only, not a calibrated fraud probability.'}
