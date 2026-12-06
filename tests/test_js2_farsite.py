import importlib.util
import hashlib
import json
from pathlib import Path
import pytest

ROOT=Path(__file__).parents[1]
spec=importlib.util.spec_from_file_location('js2',ROOT/'automation/js2_farsite.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)


def fixture(tmp_path,days=60):
    engine=tmp_path/'engine';engine.mkdir();(engine/'l.lcp').write_bytes(b'landscape');(engine/'i.shp').write_bytes(b'ignition')
    case={'model_id':'farsite','engine_commit':m.ENGINE,'review':{'horizon_s':days*86400},'generated_inputs':{'case.input':'FARSITE_START_TIME: 08 15 0000\nFARSITE_END_TIME: 10 14 0000\n','run.txt':'{engine_root}/l.lcp {output}/case.input {engine_root}/i.shp 0 {output}/native_farsite 1\n'},'argv':['{engine_root}/src/TestFARSITE','{output}/run.txt'],'datasets':[{'files':['l.lcp','i.shp']}]}
    p=tmp_path/'case.json';p.write_text(json.dumps(case));return engine,p


def test_stage_verify_and_tampering(tmp_path):
    engine,case=fixture(tmp_path);out=tmp_path/'staged';digest=m.stage(case,engine,out,'a'*40)
    job,c=m.verify(out,digest,'a'*40)
    assert job['horizon_s']==5184000 and job['artifact_publication']=='not-approved'
    (out/'inputs/l.lcp').write_bytes(b'changed')
    with pytest.raises(ValueError,match='changed'):m.verify(out,digest,'a'*40)


def test_reject_short_horizon_wrong_commit_and_reused_directory(tmp_path):
    engine,case=fixture(tmp_path,2)
    with pytest.raises(ValueError,match='at least60'):m.stage(case,engine,tmp_path/'staged','a'*40)
    with pytest.raises(ValueError,match='full reviewed'):m.stage(case,engine,tmp_path/'staged','main')
    d=json.loads(case.read_text());d['review']['horizon_s']=60*86400;case.write_text(json.dumps(d));out=tmp_path/'staged';digest=m.stage(case,engine,out,'a'*40)
    with pytest.raises(FileExistsError):m.stage(case,engine,out,'a'*40)
    with pytest.raises(ValueError,match='model identity'):m.verify(out,digest,'b'*40)
    with pytest.raises(ValueError,match='digest'):m.verify(out,'0'*64,'a'*40)


def test_path_escape_and_arbitrary_commands_rejected(tmp_path):
    engine,p=fixture(tmp_path);case=json.loads(p.read_text());case['datasets'][0]['files'].append('../outside');p.write_text(json.dumps(case))
    with pytest.raises(ValueError,match='escapes'):m.stage(p,engine,tmp_path/'out','a'*40)
    case['argv']=['sh','-c','anything']
    with pytest.raises(ValueError,match='fixed FARSITE'):m.validate_case(case)


def test_preview_can_be_inspected_but_not_dispatched(tmp_path):
    engine,case=fixture(tmp_path);out=tmp_path/'preview';digest=m.stage(case,engine,out,'a'*40,preview=True)
    with pytest.raises(ValueError,match='not dispatchable'):m.verify(out,digest,'a'*40)
    job,_=m.verify(out,digest,'a'*40,allow_preview=True)
    assert job['dispatchable'] is False
