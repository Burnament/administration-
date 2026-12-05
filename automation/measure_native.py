"""Measure one native model command; never substitute contract normalization for simulation."""
import argparse
from datetime import datetime,timezone
import hashlib
import json
import os
from pathlib import Path
import platform
import signal
import subprocess
import sys
import time


def sha(path):
    h=hashlib.sha256()
    with Path(path).open('rb') as f:
        for block in iter(lambda:f.read(1024*1024),b''):h.update(block)
    return h.hexdigest()


def measure(case,engine_root,output, *, timeout=300):
    engine_root,output=Path(engine_root).resolve(),Path(output).resolve()
    if output.exists():raise FileExistsError('Choose a new immutable native-run directory')
    if case['purpose'] not in ('native-smoke','tournament') or not case['argv'] or not 0<timeout<=3600:
        raise ValueError('Native case needs a purpose, argv and bounded timeout')
    parameters=case['parameter_inventory']
    names=[p['name'] for p in parameters['entries']]
    if len(names)!=len(set(names)):raise ValueError('Duplicate parameter inventory entry')
    if any(type(p['dimensions']) is not int or p['dimensions']<1 or p['kind'] not in ('fixed','calibrated','learned') for p in parameters['entries']):
        raise ValueError('Invalid scalar parameter dimensions or kind')
    complete=parameters['coverage']=='complete-effective-configuration'
    if not case['expected_outputs'] or any('..' in Path(p).parts for p in case['expected_outputs']):
        raise ValueError('Declare bounded relative expected-output patterns')
    actual=subprocess.run(['git','rev-parse','HEAD'],cwd=engine_root,capture_output=True,text=True,check=True).stdout.strip()
    if actual!=case['engine_commit']:raise ValueError('Engine checkout differs from pinned case')
    patch=subprocess.run(['git','diff','--binary','HEAD','--'],cwd=engine_root,capture_output=True,text=True,check=True).stdout
    dirty=bool(subprocess.run(['git','status','--porcelain'],cwd=engine_root,capture_output=True,text=True,check=True).stdout)
    native_executables=[]
    for relative in case.get('native_executables',[]):
        path=(engine_root/relative).resolve()
        if not path.is_relative_to(engine_root) or not path.is_file():raise ValueError('Native executable escapes engine root or is missing')
        native_executables.append(dict(path=relative,sha256=sha(path)))
    data=[];seen=set()
    for dataset in case['datasets']:
        key=dataset['dataset_id'],dataset['version']
        if key in seen:raise ValueError('Duplicate logical dataset/version')
        seen.add(key);assets=[]
        for rel in dataset['files']:
            p=(engine_root/rel).resolve()
            if not p.is_relative_to(engine_root) or not p.is_file():raise ValueError('Input escapes engine root or is missing')
            assets.append(dict(path=rel,sha256=sha(p),size_bytes=p.stat().st_size))
        data.append(dict(dataset_id=key[0],version=key[1],role=dataset['role'],assets=assets))
    substitutions=dict(engine_root=str(engine_root),output=str(output))
    argv=[arg.format(**substitutions) for arg in case['argv']]
    executable=Path(argv[0]).resolve()
    if not executable.is_file():raise ValueError('Native executable is missing')
    cwd=Path(case.get('cwd','{engine_root}').format(**substitutions)).resolve()
    dirs=[(output/name).resolve() for name in case.get('output_directories',[])]
    if any(not p.is_relative_to(output) for p in dirs):raise ValueError('Output preparation escapes run directory')
    output.mkdir(parents=True)
    for path in dirs:path.mkdir(parents=True,exist_ok=True)
    generated=[]
    for name,text in case.get('generated_inputs',{}).items():
        target=(output/name).resolve()
        if not target.is_relative_to(output):raise ValueError('Generated input escapes output directory')
        target.parent.mkdir(parents=True,exist_ok=True)
        for key,value in substitutions.items():text=text.replace('{'+key+'}',value)
        target.write_text(text);generated.append(dict(path=name,sha256=sha(target),size_bytes=target.stat().st_size))
    started=time.monotonic();timed_out=False
    with (output/'stdout.log').open('wb') as stdout,(output/'stderr.log').open('wb') as stderr:
        child=subprocess.Popen(argv,cwd=cwd,stdout=stdout,stderr=stderr,start_new_session=True,env=dict(os.environ,**case.get('environment',{})))
        while True:
            pid,status,usage=os.wait4(child.pid,os.WNOHANG)
            if pid:break
            if time.monotonic()-started>timeout:
                os.killpg(child.pid,signal.SIGKILL);timed_out=True
                _,status,usage=os.wait4(child.pid,0);break
            time.sleep(.02)
        child.returncode=os.waitstatus_to_exitcode(status)
    wall=time.monotonic()-started
    missing=[pattern for pattern in case['expected_outputs'] if not list(output.glob(pattern))]
    successful=child.returncode==0 and not timed_out and not missing
    accounting=dict(schema_version='1.0.0',review_status='pending',
        parameters=dict(coverage=parameters['coverage'],
            active_scalar_count=sum(p['dimensions'] for p in parameters['entries']) if complete else None,
            calibrated_scalar_count=sum(p['dimensions'] for p in parameters['entries'] if p['kind'] in ('calibrated','learned')) if complete else None,
            declared_scalar_count=sum(p['dimensions'] for p in parameters['entries']),entries=parameters['entries']),
        data=dict(coverage=case['data_coverage'],logical_dataset_count=len(data),
            staged_input_bytes=sum(a['size_bytes'] for d in data for a in d['assets']),transferred_bytes=None,datasets=data,generated_configuration=generated),
        compute=dict(wall_seconds=wall,cpu_seconds=usage.ru_utime+usage.ru_stime,
            peak_process_rss_bytes=usage.ru_maxrss*(1 if sys.platform=='darwin' else 1024),
            scope='native-local-process-tree',device=case.get('device','cpu'),
            cache_state=case.get('cache_state','uncontrolled'),scope_limits='No remote-node, GPU or aggregate-concurrent-memory accounting',
            hardware_id=case['hardware_id'],architecture=platform.machine(),os=platform.system(),logical_cpus=os.cpu_count(),
            accelerator_seconds=None,compute_usd=None,preparation_cpu_seconds=None,training_cpu_seconds=None))
    report=dict(schema_version='1.0.0',model_id=case['model_id'],scenario_id=case['scenario_id'],purpose=case['purpose'],
        timestamp=datetime.now(timezone.utc).isoformat(),engine_commit=actual,engine_dirty=dirty,
        engine_patch_sha256=hashlib.sha256(patch.encode()).hexdigest() if patch else None,executable_sha256=sha(executable),
        argv=case['argv'],native_executables=native_executables,environment=case.get('environment',{}),status='completed' if successful else 'failed',exit_code=child.returncode,
        timed_out=timed_out,missing_outputs=missing,accounting=accounting,
        measurement_implementation_sha256=sha(__file__),case_sha256=hashlib.sha256(json.dumps(case,sort_keys=True).encode()).hexdigest(),
        scientific_accuracy_validated=False,eligible_for_benchmark=False)
    (output/'native-run.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    return report


def main(argv=None):
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--case',type=Path,required=True);p.add_argument('--engine-root',type=Path,required=True)
    p.add_argument('--output',type=Path,required=True);p.add_argument('--timeout',type=float,default=300)
    a=p.parse_args(argv)
    r=measure(json.loads(a.case.read_text()),a.engine_root,a.output,timeout=a.timeout)
    print(json.dumps(r,indent=2))
    return 0 if r['status']=='completed' else 1


if __name__=='__main__':raise SystemExit(main())
