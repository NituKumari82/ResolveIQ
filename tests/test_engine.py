import pathlib,sys,pytest
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parents[1]))
import engine
from fastapi.testclient import TestClient
from app import app
@pytest.fixture(autouse=True)
def db(tmp_path,monkeypatch):
    monkeypatch.setattr(engine,'DB',str(tmp_path/'test.sqlite')); monkeypatch.delenv('OPENAI_API_KEY',raising=False)
def update(s,text): engine.advance(s,text); engine.save(s); return s
def collection(fail=False):
    s=engine.create('The collection dashboard is showing incorrect numbers.',fail); return update(s,'scope: today, all agents')
def product():
    s=engine.create('We need AI to improve agent productivity.'); return update(s,'problem: manual notes take time; users: call agents; baseline: 5 minutes per call; target: 3 minutes per call')
def test_bug_reproduction_patch():
    s=collection(); assert s['status']=='awaiting_approval'; assert s['proposal']['kind']=='sandbox_pull_request'; assert 'settled' in s['proposal']['diff']; assert any(e['kind']=='baseline_tests' and not e['data']['passed'] for e in s['evidence']); assert any(e['kind']=='candidate_tests' and e['data']['result']['passed'] for e in s['evidence']); assert "== 'paid'" in (engine.ROOT/'sandbox/collection.py').read_text()
def test_product_context_no_invention():
    s=engine.create('We need AI to improve agent productivity.'); assert s['prd'] is None; update(s,'problem: notes take time'); assert s['pending_field']=='users'; assert s['facts']['problem']=='notes take time'; assert s['prd'] is None
    s=product() if False else update(s,'users: call agents; baseline: 5 min; target: 3 min'); assert s['prd']['success_metric']=='3 min'; assert s['ticket'] is None
    engine.action(s,'approve','reviewer'); assert s['ticket']['prd_version']==1
    engine.action(s,'delivered','engineer'); engine.action(s,'verify','requester','no'); assert s['status']=='reopened'
def test_reclassification():
    s=engine.create('The system is not allowing agents to call customers after 7 PM. Please fix this.'); assert s['classification']=='bug'; update(s,'scope: India agents'); assert s['classification']=='operational'; assert s['decisions'][-1]['from']=='bug'; assert s['proposal']['kind']=='compliance_review'
def test_conflict_preserves_version():
    s=product(); update(s,'target: 1 minute per call'); assert s['status']=='conflict'; assert s['facts']['target']=='3 minutes per call'; assert s['prd']['version']==1
    engine.action(s,'resolve_conflict','reviewer','proposed'); assert s['prd']['version']==2; assert s['prd_history'][0]['target']=='3 minutes per call'; assert s['facts']['target']=='1 minute per call'
def test_failed_fix_escalates():
    s=collection(True); assert s['status']=='escalated'; assert s['proposal'] is None; assert len([e for e in s['evidence'] if e['kind']=='candidate_tests'])==2; assert s['ticket']['evidence']
def test_duplicate_and_persistence():
    s=engine.create('Need a new export feature'); t=engine.create('Need a new export feature'); assert t['classification']=='duplicate' and t['duplicate_of']==s['id']; assert engine.load(s['id'])['pending_field']=='problem'
def test_unknown_bug_safe_escalation():
    s=engine.create('The dialer is slow'); update(s,'expected: 1 second; actual: 15 seconds; scope: all users'); assert s['status']=='escalated'; assert s['proposal'] is None

def test_api_roles_and_close():
    client=TestClient(app); req={'Authorization':'Bearer demo-requester'}; rev={'Authorization':'Bearer demo-reviewer'}
    assert client.get('/api/cases').status_code==401
    s=client.post('/api/cases',headers=req,json={'text':'The collection dashboard is showing incorrect numbers.'}).json(); url='/api/cases/'+s['id']; client.post(url+'/messages',headers=req,json={'text':'scope: today'})
    assert client.post(url+'/actions',headers=req,json={'op':'approve'}).status_code==403
    assert client.post(url+'/actions',headers=rev,json={'op':'approve'}).json()['status']=='awaiting_verification'
    assert client.post(url+'/actions',headers=req,json={'op':'verify','value':'yes'}).json()['status']=='closed'
def test_followup():
    s=engine.create('Need new reports'); engine.action(s,'followup','requester'); assert len(s['followups'])==1

def test_live_sandbox_sql_and_policy():
    s=collection(); repro=next(e['data'] for e in s['evidence'] if e['kind']=='reproduction'); assert repro=={'actual':800,'expected':1000,'delta':200,'basis':'Active finance policy v2; SQL SUM of paid + settled'}
    assert engine.service.call('18:59')['status']==200 and engine.service.call('19:00')['status']==403
    docs=next(e['data'] for e in s['evidence'] if e['kind']=='knowledge'); assert docs['active'][0]['version']==2 and docs['superseded'][0]['version']==1

def test_candidate_review_retests_and_reuses_history():
    s=collection(); engine.action(s,'approve','reviewer'); assert any(e['kind']=='approved_candidate_retest' and e['data']['passed'] for e in s['evidence']); engine.action(s,'verify','requester','yes'); engine.save(s)
    t=engine.create('Collection dashboard totals are incorrect again'); assert any(e['kind']=='historical_cases' for e in t['evidence'])

def test_llm_failure_falls_back(monkeypatch):
    monkeypatch.setenv('OPENAI_API_KEY','invalid-test-key')
    def offline(*args,**kwargs): raise TimeoutError('offline')
    monkeypatch.setattr(engine.urllib.request,'urlopen',offline)
    s=engine.create('Need a new export feature'); assert s['classification']=='feature'; assert any(e['event']=='planner_failure' for e in s['audit'])
