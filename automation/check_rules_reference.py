"""Check a local discovery reference against the selected administration policy."""
import argparse
import hashlib
import json
import importlib.util
from pathlib import Path


def check(root,admin):
    root,admin=Path(root),Path(admin)
    ref=root/'config/tournament-rules.json'
    if not ref.exists():
        if (root/'config/native.json').exists() or (root/'config/model.json').exists() or root.name in [r['name'] for r in json.loads((admin/'config/organization.json').read_text())['repositories'] if r['role'] in ('model','template')]:
            raise ValueError('Model/template repository is missing tournament rules discovery')
        return
    d=json.loads(ref.read_text());source=admin/'src/burnament_admin/tournament-rules.json';policy=json.loads(source.read_text())
    if d['rules_sha256']!=hashlib.sha256(source.read_bytes()).hexdigest() or d['ruleset_id']!=policy['ruleset_id']:raise ValueError('Rules reference is stale relative to selected administration checkout')
    spec=importlib.util.spec_from_file_location('rules_sync',admin/'automation/sync_rules.py');module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module);module.sync(root,admin,check=True)
    if 'administration-/tournament-rules/' not in (root/'docs/tournament-rules.md').read_text():raise ValueError('Missing authoritative rulebook link')
    if root.name not in ('analytics','public_dashboard') and 'config/tournament-rules.json' not in (root/'AGENTS.md').read_text():raise ValueError('Agents cannot discover rules locally')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',default='.');a=p.parse_args();check(a.root,Path(__file__).resolve().parents[1]);print('Tournament rules discovery passed')
