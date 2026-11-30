from fastapi.testclient import TestClient
import main

def test_workflow(tmp_path, monkeypatch):
    monkeypatch.setattr(main,'DB',tmp_path/'test.db')
    c=TestClient(main.app)
    assert c.get('/api/health').status_code==200
    r=c.post('/api/runs',json={'count':50}); assert r.status_code==201
    data=r.json(); rid=data['id']; cid=data['results'][0]['id']
    assert len(data['results'])==50
    assert c.get('/api/runs').json()[0]['id']==rid
    r=c.post(f'/api/runs/{rid}/cases/{cid}/reviews',json={'decision':'Dismiss flag','note':'Synthetic test'})
    assert r.status_code==201 and len(r.json()['reviews'])==1
    assert c.get(f'/api/runs/{rid}').json()['reviews'][0]['note']=='Synthetic test'
    assert c.post('/api/runs',json={'count':1001}).status_code==422
    assert c.get('/api/runs/missing').status_code==404
