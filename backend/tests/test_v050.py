from network_agent import analyze_network
from llm_validator import validate_and_render

def test_shared_address():
    r=analyze_network([{'id':'A','address':' Demo '},{'id':'B','address':'demo'},{'id':'C','address':None}])
    assert r['linked_providers']==2 and r['shared_address_groups']==1
    assert r['clusters'][0]['providers']==['A','B']

def test_missing_addresses_not_linked():
    assert analyze_network([{'id':'A','address':None},{'id':'B','address':' '}])['clusters']==[]

def test_diagnostic():
    summary={'providers':0,'risk_distribution':{},'missing_activity_area':0,'evidence_counts':{},'priority_sample':[]}
    _, result=validate_and_render('not JSON',summary)
    assert result['status']=='fallback' and result['reason']
