import copy
import hashlib
import json
from pathlib import Path
import pytest
from burnament_admin import rules


def reviewed():
    p,d=rules.policy();p['status']='ratified'
    m=dict(parameters=dict(tournament=dict(ruleset_id=p['ruleset_id'],rules_sha256=d,competition='largest'),accounting=dict(schema_version='1.0.0',review_status='approved',parameters={},data={},compute={})))
    r=dict(schema_version='1.0.0',manifest_sha256=hashlib.sha256(json.dumps(m,sort_keys=True,separators=(',',':')).encode()).hexdigest(),rules_sha256=d,decisions=[dict(scope=s,decision='approved',reviewer_role='institutional-reviewer',evidence_reference='review-ledger/item',evidence_sha256='1'*64) for s in p['required_review_scopes']])
    return p,d,m,r


def test_proposed_policy_fails_closed():
    p,d,m,r=reviewed()
    with pytest.raises(ValueError,match='proposed'):rules.validate_tournament(m,r)


def test_approved_review_is_bound_to_manifest_and_rules(monkeypatch):
    p,d,m,r=reviewed();monkeypatch.setattr(rules,'policy',lambda:(p,d))
    assert rules.validate_tournament(m,r)['competition']=='largest'
    r['manifest_sha256']='2'*64
    with pytest.raises(ValueError,match='exact'):rules.validate_tournament(m,r)


@pytest.mark.parametrize('bad',['digest','competition','scope','decision','evidence','accounting'])
def test_invalid_reviews_and_acknowledgments(monkeypatch,bad):
    p,d,m,r=reviewed();monkeypatch.setattr(rules,'policy',lambda:(p,d))
    if bad=='digest':m['parameters']['tournament']['rules_sha256']='2'*64
    elif bad=='competition':m['parameters']['tournament']['competition']='invented'
    elif bad=='scope':r['decisions'].pop()
    elif bad=='decision':r['decisions'][0]['decision']='pending'
    elif bad=='evidence':r['decisions'][0]['evidence_sha256']='0'*64
    else:m['parameters']['accounting']['review_status']='pending'
    r['manifest_sha256']=hashlib.sha256(json.dumps(m,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    with pytest.raises(ValueError):rules.validate_tournament(m,r)


def test_local_model_rules_references_match_if_checkouts_available():
    root=Path(__file__).parents[2];_,digest=rules.policy()
    registry=json.loads((Path(__file__).parents[1]/'config/organization.json').read_text())
    for repo in registry['repositories']:
        if repo['role']!='model':continue
        local=root/repo['name']
        if not local.is_dir():continue
        reference=json.loads((local/'config/tournament-rules.json').read_text())
        assert reference['rules_sha256']==digest
        assert 'official administration rulebook' in (local/'docs/tournament-rules.md').read_text()


def test_version_specific_license_register_is_not_clearance():
    root=Path(__file__).parents[1]
    register=json.loads((root/'docs/legal/license-register.json').read_text())
    registry=json.loads((root/'config/organization.json').read_text())
    assert {r['model_id'] for r in register['models']}=={r['name'] for r in registry['repositories'] if r['role']=='model'}
    assert register['legal_review']=='pending'
    for row in register['models']:
        assert row['review_status']=='pending'
        if row['commit']:
            assert len(row['commit'])==40 and len(row['sha256'])==64
            assert row['commit'] in row['source_url']
