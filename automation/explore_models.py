"""Bounded exploratory native searches. This never creates tournament acceptance."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import time
import sys


OBJECTIVES=['half','two_thirds','largest','fastest','compute']


def run(root,shared,campaign,python):
    root=Path(root).resolve();shared=Path(shared).resolve();runs=[];started=time.monotonic()
    for model in ['elmfire','farsite','cell2fire','wrf-sfire']:
        repo=root/model;cpu=0
        for objective in OBJECTIVES:
            for variant in [0,1]:
                candidate=f'{objective}-v{variant}';out=repo/'results'/campaign/candidate;report=out/'native-run.json'
                case=(repo/'.local/search-cases'/candidate/'case.json' if model=='wrf-sfire' else repo/'.local/engine/burnament-search'/candidate/'case.json')
                if cpu>180 or time.monotonic()-started>1800:raise RuntimeError('Exploration budget exhausted; preserve partial ledger')
                if not case.exists():
                    prep=subprocess.run([python,'automation/prepare_search.py','--shared',str(shared),'--candidate',candidate,'--objective',objective,'--variant',str(variant)],cwd=repo,capture_output=True,text=True,timeout=30)
                    if prep.returncode:raise RuntimeError(model+' candidate preparation failed: '+prep.stderr[-1000:])
                if not report.exists():
                    helper='automation/run_native_container.py' if model=='wrf-sfire' else 'automation/run_native.py'
                    log=repo/'results'/campaign/(candidate+'.driver.log');log.parent.mkdir(parents=True,exist_ok=True)
                    with log.open('w') as f:result=subprocess.run([python,helper,'--case',str(case),'--output',str(out),'--timeout','60'],cwd=repo,stdout=f,stderr=subprocess.STDOUT,timeout=90)
                    if not report.exists():
                        runs.append(dict(model_id=model,candidate_id=candidate,objective=objective,status='driver-failed',exit_code=result.returncode));print(model,candidate,'driver-failed',flush=True);continue
                native=json.loads(report.read_text());cost=native['accounting']['compute']['cpu_seconds'];cpu+=cost
                item=dict(model_id=model,candidate_id=candidate,objective=objective,status=native['status'],cpu_seconds=cost,wall_seconds=native['accounting']['compute']['wall_seconds'],report_path=str(report.relative_to(repo)),report_sha256=hashlib.sha256(report.read_bytes()).hexdigest(),case_sha256=hashlib.sha256(case.read_bytes()).hexdigest(),officially_rankable=False)
                runs.append(item);print(model,candidate,native['status'],round(cost,3),'CPU-s',flush=True)
                ledger=repo/'results'/campaign/'search-ledger.json';ledger.write_text(json.dumps(dict(schema_version='1.0.0',campaign_id=campaign,scope='exploratory-native-idealized',shared_input_sha256=hashlib.sha256(shared.read_bytes()).hexdigest(),attempts=[r for r in runs if r['model_id']==model],officially_rankable=False),indent=2)+'\n')
    return runs


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--shared',type=Path,required=True);p.add_argument('--campaign',default='search-20261205');p.add_argument('--python',default=sys.executable);p.add_argument('--output',type=Path,required=True);a=p.parse_args();rows=run(a.root,a.shared,a.campaign,a.python);a.output.write_text(json.dumps(rows,indent=2)+'\n')
