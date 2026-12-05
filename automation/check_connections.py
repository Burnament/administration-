"""Read-only cross-repository contract, role and workflow handoff audit."""
import argparse
import hashlib
import json
from pathlib import Path
import yaml


def audit(root):
    root=Path(root);admin=root/'administration-';registry=json.loads((admin/'config/organization.json').read_text());models={r['repository'] for r in registry['repositories'] if r['role']=='model'}
    dispatch=json.loads((admin/'config/registry.json').read_text())['model_repositories'];issues=[];rows=[]
    if len(dispatch)!=len(set(dispatch)) or set(dispatch)!=models:issues.append('Admin dispatch/model role registry mismatch')
    for record in registry['repositories']:
        repo=root/record['name'];problems=[]
        if not repo.is_dir():problems.append('Missing checkout')
        else:
            for relative in ['src/firebench/cli.py','src/firebench/exchange.py','src/firebench/schemas/run.schema.json','src/firebench/schemas/request.schema.json']:
                if not (repo/relative).is_file() or hashlib.sha256((repo/relative).read_bytes()).digest()!=hashlib.sha256((admin/relative).read_bytes()).digest():problems.append('Shared v1 contract drift: '+relative)
            ignore=(repo/'.dockerignore').read_text().splitlines()
            if '.local' not in ignore:problems.append('Native engine cache not excluded from Docker context')
            for file in (repo/'.github/workflows').glob('*.yml'):yaml.load(file.read_text(),Loader=yaml.BaseLoader)
            if record['role']=='model':
                worker=yaml.load((repo/'.github/workflows/tournament.yml').read_text(),Loader=yaml.BaseLoader)
                if not worker['jobs']['execute'].get('uses','').startswith('Burnament/administration-/.github/workflows/model-worker.yml@'):problems.append('Worker does not delegate to shared definition')
                profile=json.loads((repo/'config/native.json').read_text())
                if profile['model_id']!=record['name']:problems.append('Native identity differs from registry')
            if record['role']=='data-commons' and 'firebench.exchange' in (repo/'.github/workflows/tournament.yml').read_text():problems.append('Data commons still runs a model worker')
        rows.append(dict(repository=record['repository'],role=record['role'],issues=problems));issues.extend(record['name']+': '+p for p in problems)
    return dict(schema_version='1.0.0',status='passed' if not issues else 'failed',repositories=rows,issues=issues,scope='Local source consistency, not hosted execution, rights clearance or scientific validity')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--root',type=Path,default=Path(__file__).resolve().parents[2]);p.add_argument('--output',type=Path);a=p.parse_args();r=audit(a.root)
    if a.output:a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps(r,indent=2));raise SystemExit(0 if r['status']=='passed' else 1)
