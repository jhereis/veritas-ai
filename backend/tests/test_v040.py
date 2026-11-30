import json
from engine import generate, investigate
from llm_validator import validate_and_render
from anomaly_detector import detect

def summary():
    return {'providers':1,'risk_distribution':{'High':1},'missing_activity_area':0,'evidence_counts':{'Capacity Agent':1},'priority_sample':[{'id':'DEMO-001','score':85,'risk':'High','evidence':[{'finding':'Licensed 42 exceeds illustrative estimate 30'}]}]}

def test_valid():
    report,v=validate_and_render(json.dumps({'priority_ids':['DEMO-001'],'actions':['verify_capacity','human_review']}),summary())
    assert v['status']=='passed' and 'Providers analyzed: 1' in report

def test_hallucination():
    report,v=validate_and_render('{"priority_ids":["FAKE"],"actions":["human_review"]}',summary())
    assert v['status']=='fallback' and 'FAKE' not in report

def test_extra_fields():
    assert validate_and_render('{"priority_ids":[],"actions":["human_review"],"providers":999}',summary())[1]['status']=='fallback'

def test_unsupported_action():
    assert validate_and_render('{"priority_ids":["DEMO-001"],"actions":["verify_registry","human_review"]}',summary())[1]['status']=='fallback'

def test_ml():
    rows=investigate(generate(120)); result=detect(rows)
    assert result==detect(rows) and result['records']==120 and result['flagged']>0
    assert all('score' not in r for r in result['cases'])

def test_small_batch():
    assert detect(investigate(generate(10)))['status']=='insufficient_data'
