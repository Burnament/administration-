import importlib.util
import json
from pathlib import Path
import sys
from types import SimpleNamespace
import pytest

ROOT=Path(__file__).parents[1]
SPEC=importlib.util.spec_from_file_location('measure_native',ROOT/'automation/measure_native.py')
m=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(m)


@pytest.fixture
def fixture(tmp_path,monkeypatch):
    monkeypatch.setattr(m.subprocess,'run',lambda *a,**k:SimpleNamespace(stdout='1'*40))
    (tmp_path/'data.txt').write_text('test input')
    case=dict(model_id='test',scenario_id='software-control',purpose='native-smoke',engine_commit='1'*40,
        hardware_id='test-only',cwd='{output}',argv=[sys.executable,'-c','from pathlib import Path; Path("result.txt").write_text("ok")'],
        expected_outputs=['result.txt'],parameter_inventory=dict(coverage='complete-effective-configuration',entries=[dict(name='x',kind='fixed',dimensions=1)]),
        data_coverage='complete-declared-inputs',datasets=[dict(dataset_id='fixture',version='1',role='model-input',files=['data.txt'])])
    return case,tmp_path


def test_measure_real_subprocess_and_assets(fixture):
    case,root=fixture
    report=m.measure(case,root,root/'run')
    assert report['status']=='completed' and not report['eligible_for_benchmark']
    a=report['accounting'];assert a['parameters']['active_scalar_count']==1
    assert a['data']['staged_input_bytes']==10 and a['compute']['wall_seconds']>0
    assert a['compute']['cpu_seconds']>=0 and a['compute']['peak_process_rss_bytes']>0
    assert a['review_status']=='pending' and len(report['executable_sha256'])==64
    with pytest.raises(FileExistsError):m.measure(case,root,root/'run')


@pytest.mark.parametrize('kind',['bad-purpose','pin','parameter','duplicate-param','escape','duplicate-data','missing-exe','output-escape'])
def test_invalid_cases_do_not_execute(fixture,kind):
    case,root=fixture
    if kind=='bad-purpose':case['purpose']='unknown'
    elif kind=='pin':case['engine_commit']='2'*40
    elif kind=='parameter':case['parameter_inventory']['entries'][0]['dimensions']=0
    elif kind=='duplicate-param':case['parameter_inventory']['entries']*=2
    elif kind=='escape':case['datasets'][0]['files']=['../outside']
    elif kind=='duplicate-data':case['datasets']*=2
    elif kind=='missing-exe':case['argv'][0]=str(root/'missing')
    else:case['expected_outputs']=['../escape']
    with pytest.raises(ValueError):m.measure(case,root,root/'run')
    assert not (root/'run').exists()


def test_timeout_and_missing_output(fixture):
    case,root=fixture
    case['argv']=[sys.executable,'-c','import time; time.sleep(10)']
    r=m.measure(case,root,root/'timeout',timeout=.04)
    assert r['timed_out'] and r['status']=='failed'
    case['argv']=[sys.executable,'-c','pass']
    r=m.measure(case,root,root/'missing')
    assert r['status']=='failed' and r['missing_outputs']==['result.txt']


def test_cli(fixture,capsys):
    case,root=fixture;p=root/'case.json';p.write_text(json.dumps(case))
    assert m.main(['--case',str(p),'--engine-root',str(root),'--output',str(root/'cli')])==0
    assert json.loads(capsys.readouterr().out)['status']=='completed'


def test_wrapped_native_executables_are_hashed_and_bounded(fixture):
    case,root=fixture;case['native_executables']=['data.txt']
    report=m.measure(case,root,root/'wrapped')
    assert report['native_executables']==[dict(path='data.txt',sha256=m.sha(root/'data.txt'))]
    case['native_executables']=['../outside']
    with pytest.raises(ValueError,match='executable escapes'):m.measure(case,root,root/'unsafe')
