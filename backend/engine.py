"""Deterministic investigation workflow; synthetic data only."""
import random
from collections import Counter

def generate(n=120, seed=42):
    rng = random.Random(seed)
    rows=[]
    for i in range(n):
        area=rng.randint(700,3500); capacity=rng.randint(15,100)
        rows.append(dict(id=f'DEMO-{i+1:03}', name=f'Synthetic Provider {i+1:03}', zip=rng.choice(['60601','60612','60622']), address=f'DEMO-SITE-{i//2 if i%11==0 else i}', licensed=capacity, activity_area=area if i%13 else None, registry=rng.choice(['verified']*8+['unverified']), presence=rng.choice(['verified']*9+['unknown'])))
    return rows

def investigate(rows):
    counts=Counter(r['address'] for r in rows)
    results=[]
    for r in rows:
        evidence=[]
        def add(agent, finding, points):
            evidence.append(dict(agent=agent,finding=finding,points=points,source='synthetic fixture'))
        area=r['activity_area']; estimate=area//35 if area is not None else None
        if estimate is None: add('Property Agent','Activity area unavailable; capacity not assessed',0)
        elif r['licensed']>estimate: add('Capacity Agent',f'Licensed {r["licensed"]} exceeds illustrative estimate {estimate}',50)
        if r['registry']=='unverified': add('Registry Agent','Registry match not verified',25)
        if r['presence']=='unknown': add('Presence Agent','Public presence unknown',10)
        if counts[r['address']]>1: add('Network Agent','Shared synthetic address; verify relationship',15)
        score=min(100,sum(e['points'] for e in evidence))
        results.append({**r,'estimated_capacity':estimate,'score':score,'risk':'High' if score>=60 else 'Medium' if score>=25 else 'Low','evidence':evidence,'review':'Pending' if evidence else 'Not flagged'})
    return results
