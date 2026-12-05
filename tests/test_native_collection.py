import base64
import importlib.util
import json
from pathlib import Path
from urllib.error import HTTPError
import pytest

ROOT=Path(__file__).parents[1]
spec=importlib.util.spec_from_file_location('collect_native',ROOT/'automation/collect_native.py');c=importlib.util.module_from_spec(spec);spec.loader.exec_module(c)


def test_source_pinned_collection_and_missing_optional_evidence(monkeypatch):
    registry=dict(repositories=[dict(role='model',name='m',repository='Burnament/m')])
    seen=[]
    def github(path):
        seen.append(path)
        if path.endswith('HEAD'):return dict(sha='1'*40)
        if 'evidence/' in path:raise HTTPError(path,404,'missing',None,None)
        return dict(encoding='base64',content=base64.b64encode(json.dumps(dict(model_id='m',status='deferred-licensed',scope='not run')).encode()).decode())
    monkeypatch.setattr(c,'github_json',github)
    result=c.collect_online(registry)
    assert result['models'][0]['measurement'] is None
    assert result['source_commits']['m']=='1'*40
    assert all('?ref='+'1'*40 in path for path in seen if 'contents/' in path)


def test_collection_error_is_explicit(monkeypatch):
    def fail(path):raise OSError('unavailable')
    monkeypatch.setattr(c,'github_json',fail)
    result=c.collect_online(dict(repositories=[dict(role='model',name='m',repository='Burnament/m')]))
    assert result['collection_errors']=={'m':'OSError'} and result['models'][0]['status']=='not-inspected'
