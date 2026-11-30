from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal
from pathlib import Path
import sqlite3, json, uuid
from datetime import datetime, timezone
from engine import generate, investigate

app = FastAPI(title='VERITAS AI Automation', version='0.2.0')
DB = Path(__file__).with_name('veritas.sqlite3')
def now(): return datetime.now(timezone.utc).isoformat()
def connect():
    c=sqlite3.connect(DB); c.row_factory=sqlite3.Row
    c.execute('CREATE TABLE IF NOT EXISTS runs (id TEXT PRIMARY KEY, created TEXT, payload TEXT)')
    c.execute('CREATE TABLE IF NOT EXISTS reviews (id INTEGER PRIMARY KEY, run_id TEXT, case_id TEXT, decision TEXT, note TEXT, created TEXT)')
    return c
class RunRequest(BaseModel):
    count: int = Field(default=120, ge=1, le=1000)
    seed: int = 42
class Review(BaseModel):
    decision: Literal['Needs further verification','Dismiss flag','Escalate for investigation']
    note: str = Field(min_length=1,max_length=2000)
@app.get('/api/health')
def health(): return {'status':'ok','mode':'synthetic'}
@app.post('/api/runs',status_code=201)
def create_run(req:RunRequest):
    stages=[]
    rows=generate(req.count,req.seed); stages.append({'name':'Data ingestion','status':'completed','records':len(rows)})
    results=investigate(rows)
    for name in ['Capacity validation','Registry and presence checks','Entity network checks','Risk scoring','Evidence consolidation']:
        stages.append({'name':name,'status':'completed','records':len(results)})
    rid=str(uuid.uuid4()); created=now(); payload={'id':rid,'created':created,'mode':'synthetic','stages':stages,'results':results}
    with connect() as c: c.execute('INSERT INTO runs VALUES (?,?,?)',(rid,created,json.dumps(payload)))
    return payload
@app.get('/api/runs')
def list_runs():
    with connect() as c: return [dict(r) for r in c.execute('SELECT id,created FROM runs ORDER BY created DESC')]
@app.get('/api/runs/{rid}')
def get_run(rid:str):
    with connect() as c:
        row=c.execute('SELECT payload FROM runs WHERE id=?',(rid,)).fetchone()
        if not row: raise HTTPException(404,'Run not found')
        data=json.loads(row['payload']); data['reviews']=[dict(r) for r in c.execute('SELECT * FROM reviews WHERE run_id=? ORDER BY id',(rid,))]; return data
@app.post('/api/runs/{rid}/cases/{cid}/reviews',status_code=201)
def review(rid:str,cid:str,req:Review):
    data=get_run(rid)
    if not any(r['id']==cid for r in data['results']): raise HTTPException(404,'Case not found')
    with connect() as c: c.execute('INSERT INTO reviews(run_id,case_id,decision,note,created) VALUES (?,?,?,?,?)',(rid,cid,req.decision,req.note,now()))
    return get_run(rid)

@app.post('/api/runs/{rid}/ai-report')
def ai_report(rid: str):
    from bedrock_agent import analyze
    import logging
    data = get_run(rid)
    try:
        return analyze(data)
    except Exception:
        logging.getLogger(__name__).exception('AI report failed')
        raise HTTPException(502, 'AI report unavailable; check backend logs')
