"""Build the model roster from the admin registry; missing evidence never means ready."""
import argparse
import base64
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.error import HTTPError

from collect_native import github_json

ADMIN = Path(__file__).resolve().parents[1]
FILES = ('config/native.json', 'evidence/native-smoke.json', 'evidence/optimization-summary.json')
GATES = ('data', 'rights', 'benchmarks')


def reviewed_gate(review, gate, commit):
    record = review.get(gate, {})
    if (record.get('status') == 'approved' and record.get('source_commit') == commit
            and re.fullmatch(r'[0-9a-f]{40}', commit or '')
            and record.get('evidence_url', '').startswith('https://')
            and record.get('reviewed_at') and record.get('reviewer')):
        return 'approved'
    return 'pending' if record else 'not assessed'


def collect(registry, assessments, root, online=False):
    rows = []
    for model in registry['repositories']:
        if model['role'] != 'model':
            continue
        name, repository = model['name'], model['repository']
        if not re.fullmatch(r'[A-Za-z0-9_.-]+', name) or not re.fullmatch(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+', repository):
            raise ValueError('Invalid registry identity')
        row = dict(model_id=name, repository=repository, source_commit=None, errors=[], hashes={},
                   native='not inspected', scope='', smoke=None, exploratory=False, ci=None)
        docs = {}
        try:
            if online:
                commit = github_json('repos/' + repository + '/commits/HEAD')['sha']
            else:
                commit = subprocess.check_output(['git', '-C', str(Path(root) / name), 'rev-parse', 'HEAD'], text=True, stderr=subprocess.DEVNULL).strip()
                row['dirty'] = bool(subprocess.check_output(['git', '-C', str(Path(root) / name), 'status', '--porcelain'], text=True))
            if not re.fullmatch(r'[0-9a-f]{40}', commit):
                raise ValueError('Invalid commit')
            row['source_commit'] = commit
            for relative in FILES:
                try:
                    if online:
                        response = github_json('repos/' + repository + '/contents/' + relative + '?ref=' + commit)
                        if response.get('encoding') != 'base64':
                            raise ValueError('Unexpected file encoding')
                        raw = base64.b64decode(response['content'], validate=False)
                    else:
                        raw = (Path(root) / name / relative).read_bytes()
                    if len(raw) > 2_000_000:
                        raise ValueError('Evidence exceeds size cap')
                    docs[relative] = json.loads(raw)
                    row['hashes'][relative] = hashlib.sha256(raw).hexdigest()
                except FileNotFoundError:
                    continue
                except HTTPError as exc:
                    if exc.code != 404:
                        row['errors'].append(relative + ': HTTP ' + str(exc.code))
                except (OSError, ValueError, KeyError, TypeError) as exc:
                    row['errors'].append(relative + ': ' + type(exc).__name__)
            profile = docs.get(FILES[0], {})
            if profile and profile.get('model_id') != name:
                raise ValueError('Native profile identity mismatch')
            row.update(native=profile.get('status', 'not inspected'), scope=profile.get('scope', ''))
            smoke = docs.get(FILES[1], {})
            if smoke:
                if smoke.get('model_id') != name or smoke.get('purpose') != 'native-smoke' or smoke.get('eligible_for_benchmark') is not False:
                    raise ValueError('Invalid smoke identity or purpose')
                row['smoke'] = {k: smoke.get(k) for k in ('status', 'timestamp', 'engine_commit')}
            exploration = docs.get(FILES[2], {})
            row['exploratory'] = (exploration.get('purpose') == 'exploratory-native-idealized'
                                  and exploration.get('officially_rankable') is False)
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
            row['errors'].append('collection: ' + type(exc).__name__)
        if online:
            try:
                runs = github_json('repos/' + repository + '/actions/runs?branch=main&per_page=100')['workflow_runs']
                checks = [r for r in runs if r.get('path', '').split('@')[0] == '.github/workflows/ci.yml']
                if checks:
                    latest = checks[0]
                    row['ci'] = {k: latest.get(k) for k in ('conclusion', 'status', 'head_sha', 'html_url', 'updated_at')}
            except (OSError, ValueError, KeyError, TypeError) as exc:
                row['errors'].append('CI: ' + type(exc).__name__)
        review = assessments.get(name, {})
        row['gates'] = {g: reviewed_gate(review, g, row['source_commit']) for g in GATES}
        if row.get('dirty'):
            row['gates'] = {g: 'pending' for g in GATES}
        row['missing'] = review.get('missing', ['Data, rights and full benchmark coverage have not been reviewed.'])
        runnable = row['native'] == 'native-smoke-verified' and row['smoke'] and row['smoke']['status'] == 'completed'
        row['ready'] = bool(runnable and not row['errors'] and all(v == 'approved' for v in row['gates'].values()))
        row['state'] = ('ready' if row['ready'] else 'evidence unavailable' if row['errors'] else
                        'partial: spread smoke' if runnable else 'partial: component only' if 'component' in row['native'] else
                        'deferred: engine access' if row['native'] == 'deferred-licensed' else
                        'blocked: platform' if row['native'].startswith('blocked') else 'setup / not assessed')
        if row['ci'] and row['ci']['head_sha'] == row['source_commit'] and row['ci']['conclusion'] in ('failure', 'timed_out', 'cancelled'):
            row['state'] = 'CI needs attention; ' + row['state']
            row['ready'] = False
        rows.append(row)
    return dict(schema_version='1.0.0', generated_at=datetime.now(timezone.utc).isoformat(),
                source='github pinned commits' if online else 'local checkout preview', models=rows)


def cell(value):
    return str(value).replace('|', '&#124;').replace('\n', ' ').replace('<', '&lt;').replace('>', '&gt;')


def render(report):
    rows = report['models']
    lines = ['# Model competition status', '',
             f"**{len(rows)} registered models · {sum(r['ready'] for r in rows)} fully ready.**", '',
             f"Updated: {report['generated_at']} · Source: {report['source']}. [Machine-readable snapshot](model-status.json).", '',
             'Registration means a model track exists; it does not mean the engine works or that results are accepted. '
             'Fully ready requires a completed spread smoke and admin-reviewed data, rights and all-benchmark evidence for the exact source commit. '
             'CI is a separate software-health signal, not proof of scientific accuracy.', '',
             '| Model | Overall state | Native engine | Data | Rights | All benchmarks | CI |',
             '| --- | --- | --- | --- | --- | --- | --- |']
    for r in rows:
        ci = r['ci']
        ci_text = 'not collected' if not ci else cell(ci['conclusion'] or ci['status']) + (' (older commit)' if ci['head_sha'] != r['source_commit'] else '')
        if ci and ci.get('html_url', '').startswith('https://github.com/'):
            ci_text = f"[{ci_text}]({ci['html_url']})"
        lines.append('| ' + ' | '.join([f"[{r['model_id']}](https://github.com/{r['repository']})", cell(r['state']), cell(r['native']),
                     *[cell(r['gates'][g]) for g in GATES], ci_text]) + ' |')
    lines += ['', '## Missing parts and evidence', '']
    for r in rows:
        lines += [f"### {r['model_id']}", '', cell(r['scope'] or 'No native profile collected.'), '']
        lines += ['- ' + cell(item) for item in r['missing']]
        if r['exploratory']:
            lines += [f"- [Exploratory benchmark probes](https://github.com/{r['repository']}/blob/{r['source_commit']}/evidence/optimization-summary.json) exist; they do not establish historical skill or official eligibility."]
        if r['smoke']:
            lines += [f"- Smoke: {cell(r['smoke']['status'])}; recorded {cell(r['smoke']['timestamp'])}."]
        if r.get('dirty'):
            lines += ['- Local checkout has uncommitted changes; this preview is not commit-pinned evidence.']
        if r['source_commit']:
            lines += [f"- Inspected source: [{r['source_commit'][:12]}](https://github.com/{r['repository']}/tree/{r['source_commit']})."]
        lines += ['- Collection gap: ' + cell(e) for e in r['errors']]
        lines += ['']
    lines += ['## How this stays current', '',
              'The model rows come from `config/organization.json` entries with role `model`. Registering a new model there automatically adds a row on the next build; missing profiles remain visible as not assessed. '
              'The existing Pages schedule refreshes this report every six hours, on main-branch pushes, manual runs and `repository-updated` dispatches. '
              'Refreshes publish to the admin website without committing generated snapshots back to Git.', '',
              'Model owners maintain `config/native.json`, `evidence/native-smoke.json` and optional exploratory summaries. '
              'Administration maintains `config/model-status-reviews.json` for missing parts and the data/rights/all-benchmark review gates. '
              'Approval requires status `approved`, full `source_commit`, `reviewer`, `reviewed_at` and an HTTPS `evidence_url` in each gate; a changed model commit invalidates that approval. '
              'Review links must document the campaign, scenarios, benchmark outputs and permitted use scope. This roster reports review records, not legal adjudication or tournament acceptance.', '',
              'Run `python automation/model_status.py` for a sibling-checkout preview, or add `--online` for public commit-pinned evidence and CI. '
              'Missing files, inaccessible repos and collection errors never become a passing readiness state. '
              'A historical smoke receipt remains dated evidence, not a fresh replay. Inspect the timestamp before relying on a saved snapshot.', '',
              '[Launch readiness](project-progress.md) · [Rights register](licenses.md) · [Benchmark goals](benchmark-goals.md)', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=ADMIN.parent)
    parser.add_argument('--output', type=Path, default=ADMIN / 'docs')
    parser.add_argument('--online', action='store_true')
    args = parser.parse_args()
    report = collect(json.loads((ADMIN / 'config/organization.json').read_text()),
                     json.loads((ADMIN / 'config/model-status-reviews.json').read_text())['models'], args.root, args.online)
    args.output.mkdir(parents=True, exist_ok=True)
    (args.output / 'model-status.json').write_text(json.dumps(report, indent=2) + '\n')
    (args.output / 'model-status.md').write_text(render(report))
    print(f"Reported {len(report['models'])} registered models")


if __name__ == '__main__':
    main()
