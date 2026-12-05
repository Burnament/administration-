"""Stage sanitized native readiness/resource metadata; never admit smoke runs as scores."""
import argparse
import base64
import os
from tempfile import TemporaryDirectory
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from urllib.parse import quote
import hashlib
import json
from pathlib import Path


def collect(root,registry):
    root=Path(root);rows=[]
    for model in registry['repositories']:
        if model['role']!='model':continue
        repo=root/model['name'];profile=repo/'config/native.json'
        row=dict(model_id=model['name'],status='not-inspected',scope=None,measurement=None)
        if profile.is_file():
            config=json.loads(profile.read_text())
            if config['model_id']!=model['name']:raise ValueError('Native profile identity mismatch')
            row.update(status=config['status'],scope=config['scope'],profile_sha256=hashlib.sha256(profile.read_bytes()).hexdigest())
            candidates=list((repo/'results').glob('*/native-run.json'))
            published=repo/'evidence/native-smoke.json'
            if published.is_file():candidates.append(published)
            records=[]
            for path in candidates:
                if path.stat().st_size>2000000:raise ValueError('Native metadata exceeds size cap')
                d=json.loads(path.read_text())
                if d['model_id']!=model['name'] or d['purpose']!='native-smoke' or d['eligible_for_benchmark'] is not False:
                    raise ValueError('Only clearly marked model-owned native smoke metadata can be collected')
                records.append((d['timestamp'],path,d))
            if records:
                _,path,d=max(records,key=lambda r:r[0])
                a=d['accounting'];p=a['parameters'];data=a['data'];cpu=a['compute']
                row['measurement']=dict(status=d['status'],timestamp=d['timestamp'],scenario_id=d['scenario_id'],
                    engine_commit=d['engine_commit'],engine_dirty=d.get('engine_dirty'),
                    cpu_seconds=cpu['cpu_seconds'],wall_seconds=cpu['wall_seconds'],hardware_id=cpu['hardware_id'],
                    declared_scalar_count=p['declared_scalar_count'],active_scalar_count=p['active_scalar_count'],
                    logical_dataset_count=data['logical_dataset_count'],staged_input_bytes=data['staged_input_bytes'],
                    parameter_coverage=p['coverage'],data_coverage=data['coverage'],
                    report_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),eligible_for_benchmark=False)
        rows.append(row)
    return dict(schema_version='1.0.0',source='local-native-readiness-preview',models=rows,
                interpretation='Different smoke scenarios/hardware; counts are declared inventories, not complete parameters. No native smoke ranking or benchmark acceptance.')


def github_json(path):
    headers={'Accept':'application/vnd.github+json','User-Agent':'Burnament-native-readiness'}
    token=os.environ.get('GH_TOKEN')
    if token:headers['Authorization']='Bearer '+token
    with urlopen(Request('https://api.github.com/'+path,headers=headers),timeout=20) as response:
        raw=response.read(3000001)
    if len(raw)>3000000:raise ValueError('GitHub metadata exceeds byte cap')
    return json.loads(raw)


def collect_online(registry):
    pins={};errors={}
    with TemporaryDirectory() as temp:
        for model in registry['repositories']:
            if model['role']!='model':continue
            repo=model['repository'];name=model['name']
            try:
                commit=github_json('repos/'+repo+'/commits/HEAD')['sha']
                if len(commit)!=40 or any(c not in '0123456789abcdef' for c in commit):raise ValueError('Invalid source commit')
                pins[name]=commit
                for relative in ['config/native.json','evidence/native-smoke.json']:
                    try:content=github_json('repos/'+repo+'/contents/'+relative+'?ref='+quote(commit,safe=''))
                    except HTTPError as exc:
                        if exc.code==404:continue
                        raise
                    if content.get('encoding')!='base64':raise ValueError('Unexpected GitHub file encoding')
                    raw=base64.b64decode(content['content']);json.loads(raw)
                    target=Path(temp)/name/relative;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(raw)
            except (OSError,ValueError,KeyError,TypeError) as exc:errors[name]=type(exc).__name__
        report=collect(temp,registry)
    report.update(source='github-source-pinned-native-readiness',source_commits=pins,collection_errors=errors)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--output',type=Path,required=True)
    p.add_argument('--online',action='store_true')
    a=p.parse_args();registry=json.loads((Path(__file__).resolve().parents[1]/'config/organization.json').read_text())
    report=collect_online(registry) if a.online else collect(a.root,registry); a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(report,indent=2)+'\n')
    print('Collected metadata for',len(report['models']),'models; smoke evidence stays unranked')
