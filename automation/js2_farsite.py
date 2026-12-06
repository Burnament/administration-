"""Stage and execute immutable long FARSITE jobs on an existing JS2 Docker runner."""
import argparse
from datetime import datetime,timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess

ENGINE='4537d60ab013fa91d0b49d8efb385ffb1b3ddd13'


def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def native_window(case):
    stamps=[]
    for key in ('FARSITE_START_TIME','FARSITE_END_TIME'):
        match=re.search(r'^'+key+r':\s*(\d+\s+\d+\s+\d+)',case['generated_inputs']['case.input'],re.M)
        if not match:raise ValueError('Missing native calendar window')
        stamps.append(datetime.strptime('2000 '+match.group(1),'%Y %m %d %H%M'))
    if stamps[1]<=stamps[0]:raise ValueError('Declare a same-calendar-year positive native window')
    return int((stamps[1]-stamps[0]).total_seconds())


def validate_case(case):
    if case['model_id']!='farsite' or case['engine_commit']!=ENGINE:raise ValueError('Only the pinned FARSITE fork is allowed')
    if case['review']['horizon_s']<60*86400 or native_window(case)!=case['review']['horizon_s']:raise ValueError('Long jobs require at least60 simulation days and a matching native window')
    if set(case['generated_inputs'])!={'case.input','run.txt'}:raise ValueError('Unexpected generated file paths')
    if case['argv']!=['{engine_root}/src/TestFARSITE','{output}/run.txt']:raise ValueError('Only fixed FARSITE execution is supported')
    tokens=case['generated_inputs']['run.txt'].split()
    if len(tokens)!=6 or tokens[1]!='{output}/case.input' or tokens[3]!='0' or tokens[4]!='{output}/native_farsite' or tokens[5] not in ('0','1'):raise ValueError('Unsupported native driver arguments')
    declared={p for d in case['datasets'] for p in d['files']}
    for token,extension in ((tokens[0],'.lcp'),(tokens[2],'.shp')):
        if not token.startswith('{engine_root}/') or not token.endswith(extension) or token[len('{engine_root}/'):] not in declared:raise ValueError('Native files must be declared staged inputs')
    return declared


def stage(case_path,engine,output,model_commit,cpus=8,memory_gb=32,timeout_s=151200,preview=False):
    if not re.fullmatch('[0-9a-f]{40}',model_commit):raise ValueError('Pin a full reviewed model commit')
    if not 1<=cpus<=32 or not 1<=memory_gb<=120 or not 60<=timeout_s<=4*86400:raise ValueError('Resource budget outside supported bounds')
    case=json.loads(Path(case_path).read_text());declared=validate_case(case)
    engine=Path(engine).resolve();output=Path(output)
    if output.exists():raise FileExistsError('Use a fresh job staging directory')
    paths=[]
    for relative in sorted(declared):
        p=(engine/relative).resolve()
        if Path(relative).is_absolute() or '..' in Path(relative).parts or not p.is_relative_to(engine) or not p.is_file():raise ValueError('Input escapes staging root or is missing')
        paths.append((relative,p))
    output.mkdir(parents=True)
    inventory=[]
    for relative,p in paths:
        target=output/'inputs'/relative;target.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,target)
        inventory.append(dict(path=relative,sha256=sha(target),bytes=target.stat().st_size))
    shutil.copyfile(case_path,output/'case.json')
    (output/'input-inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
    job=dict(schema_version='1.0.0',purpose='unranked-development',model_repository='Burnament/farsite',model_commit=model_commit,engine_commit=ENGINE,case_sha256=sha(output/'case.json'),input_inventory_sha256=sha(output/'input-inventory.json'),horizon_s=case['review']['horizon_s'],cpus=cpus,memory_gb=memory_gb,wall_timeout_s=timeout_s,artifact_publication='not-approved',dispatchable=not preview)
    (output/'job.json').write_text(json.dumps(job,indent=2)+'\n')
    return sha(output/'job.json')


def verify(staging,job_sha,model_commit,allow_preview=False):
    staging=Path(staging).resolve()
    if sha(staging/'job.json')!=job_sha:raise ValueError('Job digest differs from admin dispatch')
    job=json.loads((staging/'job.json').read_text())
    if job['model_commit']!=model_commit or job['model_repository']!='Burnament/farsite' or job['purpose']!='unranked-development':raise ValueError('Wrong reviewed model identity or execution purpose')
    if sha(staging/'case.json')!=job['case_sha256'] or sha(staging/'input-inventory.json')!=job['input_inventory_sha256']:raise ValueError('Case or inventory changed')
    if not job.get('dispatchable') and not allow_preview:raise ValueError('Preview job is not dispatchable; publish reviewed source and restage')
    case=json.loads((staging/'case.json').read_text());declared=validate_case(case)
    inventory=json.loads((staging/'input-inventory.json').read_text())
    if len(inventory)!=len(declared) or {a['path'] for a in inventory}!=declared:raise ValueError('Input inventory must exactly cover declared inputs')
    for asset in inventory:
        p=(staging/'inputs'/asset['path']).resolve()
        if not p.is_relative_to(staging/'inputs') or not p.is_file() or p.stat().st_size!=asset['bytes'] or sha(p)!=asset['sha256']:raise ValueError('Staged input changed or escapes root')
    if job['horizon_s']!=case['review']['horizon_s'] or not 1<=job['cpus']<=32 or not 1<=job['memory_gb']<=120 or not 60<=job['wall_timeout_s']<=4*86400:raise ValueError('Invalid immutable job budget')
    return job,case


def execute(staging,output,job_sha,model_commit,image):
    job,case=verify(staging,job_sha,model_commit);staging=Path(staging).resolve();output=Path(output).resolve()
    if output.exists():raise FileExistsError('Do not replace a prior job result')
    if os.getuid()==0:raise ValueError('Use a non-root host account')
    image_id=subprocess.check_output(['docker','image','inspect',image,'--format','{{.Id}}'],text=True).strip()
    if not re.fullmatch('sha256:[0-9a-f]{64}',image_id):raise ValueError('Missing immutable local image identity')
    output.mkdir(parents=True)
    for name,text in case['generated_inputs'].items():
        (output/name).write_text(text.replace('{engine_root}','/inputs').replace('{output}','/outputs'))
    measurement=Path(__file__).with_name('js2_native_measure.py').resolve()
    argv=['docker','run','--rm','--read-only','--network','none','--cap-drop','ALL','--security-opt','no-new-privileges','--pids-limit','256','--cpus',str(job['cpus']),'--memory',str(job['memory_gb'])+'g','--user',f'{os.getuid()}:{os.getgid()}','--tmpfs','/tmp:rw,size=256m','--mount',f'type=bind,src={staging/"inputs"},dst=/inputs,readonly','--mount',f'type=bind,src={output},dst=/outputs','--mount',f'type=bind,src={measurement},dst=/worker/measure.py,readonly','--entrypoint','python',image_id,'/worker/measure.py',str(job['wall_timeout_s'])]
    with (output/'container.log').open('wb') as log:
        result=subprocess.run(argv,stdout=log,stderr=subprocess.STDOUT)
    native_path=output/'native-process.json';native=json.loads(native_path.read_text()) if native_path.exists() else None
    completed=bool(result.returncode==0 and native and native['status']=='completed' and list(output.glob('*ArrivalTime.asc')) and list(output.glob('*Perimeters.shp')))
    record=dict(schema_version='1.0.0',job_sha256=job_sha,model_commit=model_commit,local_image_config_digest=image_id,registry_manifest_digest=None,status='completed' if completed else 'failed',container_exit_code=result.returncode,native=native,horizon_s=job['horizon_s'],officially_rankable=False,artifact_publication=job['artifact_publication'],timestamp=datetime.now(timezone.utc).isoformat())
    (output/'job-result.json').write_text(json.dumps(record,indent=2)+'\n')
    if completed:(output/'COMPLETE').write_text(sha(output/'job-result.json')+'\n')
    return record


def main():
    p=argparse.ArgumentParser(description=__doc__);sub=p.add_subparsers(dest='command',required=True)
    s=sub.add_parser('stage');s.add_argument('--preview',action='store_true');s.add_argument('--case',type=Path,required=True);s.add_argument('--engine-root',type=Path,required=True);s.add_argument('--output',type=Path,required=True);s.add_argument('--model-commit',required=True)
    v=sub.add_parser('verify');v.add_argument('--allow-preview',action='store_true');e=sub.add_parser('execute')
    for command in (v,e):
        command.add_argument('--staging',type=Path,required=True);command.add_argument('--job-sha256',required=True);command.add_argument('--model-commit',required=True)
    e.add_argument('--output',type=Path,required=True);e.add_argument('--image',required=True)
    a=p.parse_args()
    if a.command=='stage':print(stage(a.case,a.engine_root,a.output,a.model_commit,preview=a.preview));return
    if a.command=='verify':job,_=verify(a.staging,a.job_sha256,a.model_commit,allow_preview=a.allow_preview);print(json.dumps(job,indent=2));return
    r=execute(a.staging,a.output,a.job_sha256,a.model_commit,a.image);print(json.dumps(r,indent=2));raise SystemExit(0 if r['status']=='completed' else 1)


if __name__=='__main__':main()
