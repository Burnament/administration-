import base64
import importlib.util
import json
from pathlib import Path
import sys
from urllib.error import HTTPError

ROOT = Path(__file__).parents[1]
sys.path.insert(0, str(ROOT / 'automation'))
spec = importlib.util.spec_from_file_location('model_status', ROOT / 'automation/model_status.py')
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)


def registry(*names):
    return {'repositories': [dict(role='model', name=n, repository='Burnament/' + n) for n in names]
            + [dict(role='analytics', name='analytics', repository='Burnament/analytics')]}


def test_new_registration_is_visible_without_evidence(tmp_path):
    result = m.collect(registry('new-model'), {}, tmp_path)
    row = result['models'][0]
    assert row['model_id'] == 'new-model' and not row['ready']
    assert row['gates'] == {g: 'not assessed' for g in m.GATES}
    assert row['errors'] and 'new-model' in m.render(result)


def test_gate_requires_exact_commit_and_review_evidence():
    good = dict(status='approved', source_commit='a'*40, reviewer='review record', reviewed_at='2026-12-06', evidence_url='https://example.org/review')
    assert m.reviewed_gate({'rights': good}, 'rights', 'a'*40) == 'approved'
    assert m.reviewed_gate({'rights': good}, 'rights', 'b'*40) == 'pending'
    assert m.reviewed_gate({'rights': {'status': 'approved'}}, 'rights', 'a'*40) != 'approved'


def test_online_pins_files_and_does_not_promote_smoke(monkeypatch, tmp_path):
    seen=[]
    def fetch(path):
        seen.append(path)
        if path.endswith('HEAD'):return {'sha':'a'*40}
        if '/actions/' in path:return {'workflow_runs':[]}
        if 'native.json' in path:d=dict(model_id='m', status='native-smoke-verified', scope='idealized')
        elif 'native-smoke' in path:d=dict(model_id='m',purpose='native-smoke',eligible_for_benchmark=False,status='completed')
        else:raise HTTPError(path,404,'missing',None,None)
        return dict(encoding='base64',content=base64.b64encode(json.dumps(d).encode()).decode())
    monkeypatch.setattr(m,'github_json',fetch)
    report=m.collect(registry('m'),{},tmp_path,online=True)
    row=report['models'][0]
    assert row['state']=='partial: spread smoke' and not row['ready']
    assert all('?ref='+'a'*40 in p for p in seen if '/contents/' in p)
    assert '12' not in m.render(report).splitlines()[2]


def test_ci_failure_and_collection_errors_remain_visible(monkeypatch,tmp_path):
    def fetch(path):
        if path.endswith('HEAD'):return {'sha':'a'*40}
        if '/actions/' in path:return {'workflow_runs':[dict(path='.github/workflows/ci.yml',head_sha='a'*40,conclusion='failure',status='completed',html_url='https://github.com/Burnament/m/actions/runs/1')]}
        raise HTTPError(path,403,'forbidden',None,None)
    monkeypatch.setattr(m,'github_json',fetch)
    report=m.collect(registry('m'),{},tmp_path,online=True)
    row=report['models'][0]
    assert not row['ready'] and row['errors']
    assert 'CI needs attention' in row['state']
    assert 'HTTP 403' in m.render(report)
