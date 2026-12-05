"""Generate/check offline rulebook copies; never edit model-owned execution code."""
import argparse
import hashlib
import json
from pathlib import Path


def render(admin):
    admin=Path(admin)
    source=(admin/'docs/tournament-rules.md').read_text()
    snapshot=source.replace('(licenses.md)','(https://burnament.github.io/administration-/licenses/)')
    prefix='# Tournament rules — linked local copy\n\nThis is a generated offline copy of the [official administration rulebook](https://burnament.github.io/administration-/tournament-rules/). Administration owns changes; do not edit this copy independently. Check `config/tournament-rules.json` against the selected admin checkout before submitting.\n\n---\n\n'
    raw=(admin/'src/burnament_admin/tournament-rules.json').read_bytes();policy=json.loads(raw)
    ref=dict(schema_version='1.0.0',ruleset_id=policy['ruleset_id'],rules_sha256=hashlib.sha256(raw).hexdigest(),status=policy['status'],source_repository='Burnament/administration-',source_path='src/burnament_admin/tournament-rules.json',rulebook='https://burnament.github.io/administration-/tournament-rules/',source_url='https://github.com/Burnament/administration-/blob/main/docs/tournament-rules.md',rulebook_source_sha256=hashlib.sha256(source.encode()).hexdigest(),local_copy_sha256=hashlib.sha256((prefix+snapshot).encode()).hexdigest())
    return prefix+snapshot,json.dumps(ref,indent=2)+'\n'


def sync(repo,admin,check=False):
    text,reference=render(admin);repo=Path(repo)
    for relative,expected in [('docs/tournament-rules.md',text),('config/tournament-rules.json',reference)]:
        path=repo/relative
        if check:
            if not path.is_file() or path.read_text()!=expected:raise ValueError('Stale/missing generated rules copy: '+relative)
        else:path.parent.mkdir(parents=True,exist_ok=True);path.write_text(expected)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--repo',type=Path,required=True);p.add_argument('--check',action='store_true');a=p.parse_args();sync(a.repo,Path(__file__).resolve().parents[1],a.check)
