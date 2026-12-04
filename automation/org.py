"""Validate public AI logs, collect pinned org evidence, and render transparency."""
import argparse
from collections import Counter
from datetime import datetime, timezone
import hashlib
from html import escape
import json
import os
from pathlib import Path
import subprocess
from urllib.error import HTTPError
from urllib.parse import quote
from urllib.request import Request, urlopen

VERSION = '1.0.0'
CATEGORIES = {'documentation', 'software', 'testing', 'visual-design', 'orchestration', 'research'}


def validate_log(text):
    entries, ids = [], set()
    required = {'schema_version', 'id', 'timestamp', 'agent', 'model', 'category', 'prompt_summary',
                'output_summary', 'artifact_paths', 'validation', 'outcome', 'human_review'}
    for line in text.splitlines():
        if not line.strip(): continue
        e = json.loads(line)
        if set(e) != required or e['schema_version'] != VERSION:
            raise ValueError('Unknown prompt-log fields or schema')
        if not all(isinstance(e[k], str) and e[k].strip() for k in ['id', 'timestamp', 'agent', 'prompt_summary', 'output_summary']):
            raise ValueError('Prompt summaries, identity and timestamp must be nonempty text')
        if e['id'] in ids: raise ValueError('Duplicate prompt-log ID')
        ids.add(e['id'])
        date = datetime.fromisoformat(e['timestamp'].replace('Z', '+00:00'))
        if date.tzinfo is None: raise ValueError('Timestamp must include a timezone')
        if e['model'] is not None and not isinstance(e['model'], str): raise ValueError('Model must be a string or null')
        if e['category'] not in CATEGORIES or e['outcome'] not in ['completed', 'partial', 'failed']:
            raise ValueError('Unknown work category or outcome')
        if e['human_review'] not in ['pending', 'approved', 'rejected', 'not-recorded']:
            raise ValueError('Unknown human review state')
        if not isinstance(e['artifact_paths'], list) or any(not isinstance(p, str) or Path(p).is_absolute() or '..' in Path(p).parts for p in e['artifact_paths']):
            raise ValueError('Artifact paths must be repository-relative')
        v = e['validation']
        if (not isinstance(v, dict) or set(v) != {'status', 'commands', 'summary'}
                or v['status'] not in ['passed', 'failed', 'pending', 'not-run']
                or not isinstance(v['commands'], list) or any(not isinstance(c, str) for c in v['commands'])
                or not isinstance(v['summary'], str)):
            raise ValueError('Malformed validation record')
        entries.append(e)
    return entries


def validate_checkout(root):
    root = Path(root)
    for file in ['AGENTS.md', 'agent.md', 'PROMPT_LOG.jsonl']:
        if not (root / file).is_file(): raise ValueError(f'Missing {file}')
    if 'AGENTS.md' not in (root / 'agent.md').read_text(): raise ValueError('agent.md must point to canonical AGENTS.md')
    return validate_log((root / 'PROMPT_LOG.jsonl').read_text())


def api(url):
    headers = {'Accept': 'application/vnd.github+json', 'User-Agent': 'Burnament-organization-report/1.0'}
    token = os.environ.get('GH_TOKEN')
    if token and url.startswith('https://api.github.com/'):
        headers['Authorization'] = 'Bearer ' + token
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return json.load(response)


def collect(inventory, local_root=None):
    repos = []
    clean_error = lambda exc: str(exc).replace(str(Path(local_root).resolve()), '[local-root]') if local_root else str(exc)
    for repo in inventory['repositories']:
        record = dict(repository=repo['repository'], role=repo['role'], website=repo['website'],
                      commit=None, content_origin='working-tree' if local_root else 'github-pinned-commit',
                      readiness={}, entries=[], errors=[], files={}, latest_workflow=None, recent_workflows=[])
        try:
            if local_root:
                root = Path(local_root) / repo['name']
                record['commit'] = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=root, check=True, capture_output=True, text=True).stdout.strip()
                def read(name): return (root / name).read_text()
            else:
                metadata = api('https://api.github.com/repos/' + repo['repository'])
                branch = metadata['default_branch']
                record['commit'] = api('https://api.github.com/repos/' + repo['repository'] + '/commits/' + quote(branch, safe=''))['sha']
                def read(name):
                    import base64
                    result = api('https://api.github.com/repos/' + repo['repository'] + '/contents/' + name + '?ref=' + record['commit'])
                    return base64.b64decode(result['content']).decode('utf-8')
                try:
                    runs = api('https://api.github.com/repos/' + repo['repository'] + '/actions/runs?per_page=100')['workflow_runs']
                    record['recent_workflows'] = [{k: run.get(k) for k in ['id', 'name', 'status', 'conclusion', 'head_sha', 'html_url', 'updated_at']} for run in runs]
                    if runs:
                        record['latest_workflow'] = record['recent_workflows'][0]
                except (HTTPError, OSError, KeyError) as exc:
                    record['errors'].append('Workflow metadata unavailable: ' + str(exc))
            for name in ['AGENTS.md', 'agent.md', 'PROMPT_LOG.jsonl']:
                try:
                    text = read(name)
                    record['files'][name] = hashlib.sha256(text.encode()).hexdigest()
                    record['readiness'][name] = bool(text.strip())
                    if name == 'PROMPT_LOG.jsonl': record['entries'] = validate_log(text)
                    if name == 'agent.md' and 'AGENTS.md' not in text: raise ValueError('agent.md lacks canonical link')
                except (OSError, HTTPError, ValueError, KeyError) as exc:
                    record['readiness'][name] = False
                    record['errors'].append(name + ': ' + clean_error(exc))
        except (OSError, HTTPError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
            record['errors'].append(clean_error(exc))
        repos.append(record)
    return dict(schema_version=VERSION, collected_at=datetime.now(timezone.utc).isoformat(),
                source='local-preview' if local_root else 'public-github', repositories=repos)


def bars(title, counts):
    height = max(160, 80 + 42 * len(counts)); maximum = max([1] + list(counts.values()))
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 780 {height}" role="img" aria-label="{escape(title)}">',
             f'<rect width="780" height="{height}" fill="#f4f6f6"/><g font-family="system-ui,sans-serif" fill="#182c31">',
             f'<text x="20" y="30" font-size="20">{escape(title)}</text>']
    for i, (label, count) in enumerate(sorted(counts.items())):
        y = 60 + 42 * i
        parts += [f'<text x="20" y="{y+16}" font-size="14">{escape(label)}</text>',
                  f'<rect x="190" y="{y}" width="{count/maximum*490:.1f}" height="24" fill="#c34d2f"/>',
                  f'<text x="700" y="{y+17}" font-size="14">{count}</text>']
    return '\n'.join(parts + ['</g></svg>'])


def render(snapshot, output):
    output = Path(output); output.mkdir(parents=True, exist_ok=True)
    repos = snapshot['repositories']
    entries = [(r['repository'], e) for r in repos for e in r['entries']]
    ready = sum(all(r['readiness'].get(k) for k in ['AGENTS.md', 'agent.md', 'PROMPT_LOG.jsonl']) for r in repos)
    category = Counter(e['category'] for _, e in entries)
    days = Counter(e['timestamp'][:10] for _, e in entries)
    validation = Counter(e['validation']['status'] for _, e in entries)
    statement = ['# AI transparency', '',
        'This evolving statement is generated by the administration pipeline from public,',
        'repository-level prompt logs. Each record describes when AI was used, a sanitized',
        'summary of the task, affected artifacts, validation and recorded outcome.', '',
        f"Snapshot: **{snapshot['collected_at']}** · Source: **{snapshot['source']}**.", '',
        f'**Readiness coverage:** {ready}/{len(repos)} repositories · **Recorded AI tasks:** {len(entries)}.', '',
        'Logs begin with adoption of this protocol. Missing earlier records mean unknown',
        'history, not absence of AI use. Prompt summaries are not verbatim transcripts.',
        'Model names, token counts, costs and time savings are unknown unless explicitly',
        'recorded; this report does not infer them. Validation is self-reported in logs;',
        'human review is tracked separately. Task counts do not measure AI quality or',
        'scientific validity, and completed tasks do not establish beneficial causal effects.', '',
        '![Recorded tasks by work category.](categories.svg)', '',
        '![Recorded tasks by date.](activity.svg)', '',
        '![Self-reported validation states.](validation.svg)', '',
        '## Coverage and collection health', '',
        '| Repository | Role | Agent guidance / log | Records | Latest observed workflow |',
        '| --- | --- | --- | ---: | --- |']
    for r in repos:
        state = 'ready' if all(r['readiness'].get(k) for k in ['AGENTS.md', 'agent.md', 'PROMPT_LOG.jsonl']) else 'incomplete / unavailable'
        w = r['latest_workflow']
        ci = 'Not collected' if not w else f"[{w['conclusion'] or w['status']}]({w['html_url']})"
        statement.append(f"| [{r['repository']}](https://github.com/{r['repository']}) | {r['role']} | {state} | {len(r['entries'])} | {ci} |")
    statement += ['', '## Recent organization CI/CD activity', '',
                  'GitHub collection retains up to 100 recent workflow runs per repository in the',
                  'download, with their source commits and links. This is a bounded activity',
                  'snapshot, not an exhaustive historical audit or evidence that AI caused outcomes.', '',
                  '| Repository | Observed runs | Reported conclusions / states |',
                  '| --- | ---: | --- |']
    for r in repos:
        states = Counter(w.get('conclusion') or w.get('status') or 'unknown' for w in r.get('recent_workflows', []))
        counts = ', '.join(f'{k}: {v}' for k, v in sorted(states.items())) or 'Not collected / unavailable'
        statement.append(f"| {r['repository']} | {sum(states.values())} | {counts} |")
    statement += ['', 'Workflow observations refer to the linked run and its commit. They may predate',
                  'the collected commit and are not a claim that the current tree passed CI.', '', '## Recorded uses and effects', '']
    for repo, e in sorted(entries, key=lambda x: (x[1]['timestamp'], x[0], x[1]['id']), reverse=True):
        clean = lambda value: escape(value).replace('\n', ' ').replace('|', '&#124;')
        statement += [f"### {clean(e['timestamp'])} · {clean(repo)}", '',
            f"**Use:** {clean(e['prompt_summary'])}", '', f"**Recorded effect:** {clean(e['output_summary'])}", '',
            f"**Agent:** {clean(e['agent'])} · **Model:** {clean(e['model'] or 'not recorded')} · **Outcome:** {e['outcome']} · **Human review:** {e['human_review']}.", '',
            f"**Validation:** {e['validation']['status']} — {clean(e['validation']['summary'])}", '']
    errors = [(r['repository'], err) for r in repos for err in r['errors']]
    statement += ['## Limits and reproducibility', '',
        'Collection failures and malformed logs are retained as errors in the JSON export.',
        f'This snapshot contains **{len(errors)} collection warnings/errors**. Missing repositories',
        'remain in the denominator. GitHub collection resolves a commit before reading files',
        'and records content hashes. Local previews explicitly label uncommitted working trees.', '',
        '[Download the complete snapshot and source hashes](transparency.json).', '',
        'Generated by `automation/org.py` in [administration](https://github.com/Burnament/administration-).', '']
    snapshot = dict(snapshot, summary=dict(ready_repositories=ready, total_repositories=len(repos), recorded_tasks=len(entries), collection_errors=len(errors)),
                    charts={name + '.svg': bars(title, counts) for name, title, counts in [('categories', 'Recorded AI tasks by category', category), ('activity', 'Recorded AI tasks by day', days), ('validation', 'Reported validation states', validation)]})
    (output / 'index.md').write_text('\n'.join(statement))
    (output / 'transparency.json').write_text(json.dumps(snapshot, indent=2, allow_nan=False) + '\n')
    for name, title, counts in [('categories', 'Recorded AI tasks by category', category), ('activity', 'Recorded AI tasks by day', days), ('validation', 'Reported validation states', validation)]:
        (output / (name + '.svg')).write_text(bars(title, counts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    check = sub.add_parser('validate'); check.add_argument('--root', default='.')
    record = sub.add_parser('record'); record.add_argument('--root', default='.'); record.add_argument('--entry', required=True)
    collect_parser = sub.add_parser('collect'); collect_parser.add_argument('--inventory', default='config/organization.json'); collect_parser.add_argument('--local-root'); collect_parser.add_argument('--output', required=True)
    args = parser.parse_args()
    if args.command == 'validate':
        print(json.dumps(dict(records=len(validate_checkout(args.root)), status='passed')))
    elif args.command == 'record':
        path = Path(args.root) / 'PROMPT_LOG.jsonl'
        text = path.read_text() if path.exists() else ''
        entry = json.loads(Path(args.entry).read_text())
        combined = text.rstrip() + ('\n' if text.strip() else '') + json.dumps(entry, allow_nan=False) + '\n'
        validate_log(combined); path.write_text(combined)
    else:
        snapshot = collect(json.loads(Path(args.inventory).read_text()), args.local_root)
        render(snapshot, args.output)
        print(json.dumps(dict(repositories=len(snapshot['repositories']), errors=sum(len(r['errors']) for r in snapshot['repositories']))))


if __name__ == '__main__': main()
