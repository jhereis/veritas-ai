from engine import generate, investigate

def test_reproducible():
    assert generate()==generate()

def test_bounds_and_evidence():
    for r in investigate(generate()):
        assert 0<=r['score']<=100
        assert r['score']==min(100,sum(e['points'] for e in r['evidence']))

def test_missing_area():
    r=generate(1)[0]; r.update(activity_area=None,registry='verified',presence='verified')
    out=investigate([r])[0]
    assert out['estimated_capacity'] is None and out['score']==0
    assert out['review']=='Pending'

def test_capacity():
    r=generate(1)[0]; r.update(activity_area=350,licensed=20,registry='verified',presence='verified')
    out=investigate([r])[0]
    assert out['estimated_capacity']==10 and out['score']==50
