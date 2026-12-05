import importlib.util
import json
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location('organization', Path(__file__).parents[1] / 'automation/org.py')
org = importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(org)


@pytest.fixture
def entry():
    return dict(schema_version='1.0.0', id='example', timestamp='2026-12-04T20:00:00Z', agent='test', model=None,
                category='testing', prompt_summary='Check known geometry.', output_summary='Known-shape check passed.',
                artifact_paths=['tests/test_example.py'], validation=dict(status='passed', commands=['pytest'], summary='One check passed.'),
                outcome='completed', human_review='pending')


@pytest.mark.parametrize('kind', ['duplicate', 'schema', 'timezone', 'category', 'absolute', 'unknown-model', 'validation', 'review', 'empty'])
def test_invalid_logs(entry, kind):
    if kind == 'schema': entry['unknown'] = 1
    elif kind == 'timezone': entry['timestamp'] = '2026-12-04T20:00:00'
    elif kind == 'category': entry['category'] = 'made-up'
    elif kind == 'absolute': entry['artifact_paths'] = ['/private/secret']
    elif kind == 'unknown-model': entry['model'] = {}
    elif kind == 'validation': entry['validation']['status'] = 'probably'
    elif kind == 'review': entry['human_review'] = 'assumed'
    elif kind == 'empty': entry['prompt_summary'] = ''
    text = json.dumps(entry)
    if kind == 'duplicate': text += '\n' + text
    with pytest.raises(ValueError): org.validate_log(text)


def test_local_collection_records_gaps_and_escaped_content(tmp_path, entry):
    repo = tmp_path / 'example'; repo.mkdir()
    (repo / 'AGENTS.md').write_text('# Guidance')
    (repo / 'agent.md').write_text('[canonical](AGENTS.md)')
    entry['prompt_summary'] = '<script>alert(1)</script>'
    (repo / 'PROMPT_LOG.jsonl').write_text(json.dumps(entry) + '\n')
    assert len(org.validate_checkout(repo)) == 1
    import subprocess
    subprocess.run(['git', 'init', '-q', str(repo)], check=True)
    subprocess.run(['git', '-C', str(repo), '-c', 'user.name=Test', '-c', 'user.email=test@example.invalid', 'commit', '--allow-empty', '-qm', 'fixture'], check=True)
    inventory = dict(repositories=[dict(name=n, repository='Burnament/' + n, role='model', website='https://example.invalid/') for n in ['example', 'missing']])
    snapshot = org.collect(inventory, tmp_path)
    assert len(snapshot['repositories']) == 2
    assert snapshot['repositories'][0]['entries'][0]['model'] is None
    assert snapshot['repositories'][1]['errors']
    org.render(snapshot, tmp_path / 'report')
    text = (tmp_path / 'report/index.md').read_text()
    assert '**Readiness coverage:** 1/2' in text
    assert '&lt;script&gt;' in text and '<script>' not in text
    exported = json.loads((tmp_path / 'report/transparency.json').read_text())
    assert exported['summary']['recorded_tasks'] == 1
    assert 'categories.svg' in exported['charts']
    (repo / 'agent.md').unlink()
    with pytest.raises(ValueError): org.validate_checkout(repo)


def test_public_collection_pins_file_reads_and_keeps_ci_commit(monkeypatch, entry):
    import base64
    seen = []
    def fake_api(url):
        seen.append(url)
        if '/commits/' in url: return {'sha': 'a' * 40}
        if '/contents/' in url:
            assert url.endswith('?ref=' + 'a' * 40)
            text = json.dumps(entry) if 'PROMPT_LOG' in url else 'Read AGENTS.md'
            return {'content': base64.b64encode(text.encode()).decode()}
        if '/actions/' in url:
            return {'workflow_runs': [dict(id=1, name='checks', status='completed', conclusion='success',
                head_sha='b' * 40, html_url='https://github.com/Burnament/test/actions/runs/1', updated_at=entry['timestamp'])]}
        return {'default_branch': 'main'}
    monkeypatch.setattr(org, 'api', fake_api)
    inventory = dict(repositories=[dict(name='test', repository='Burnament/test', role='model', website='https://example.invalid/')])
    snapshot = org.collect(inventory)
    row = snapshot['repositories'][0]
    assert row['commit'] == 'a' * 40
    assert row['latest_workflow']['head_sha'] == 'b' * 40
    assert row['content_origin'] == 'github-pinned-commit'
    assert not row['errors'] and row['entries'] == [entry]
    assert len(row['files']) == 3


def test_record_cli_is_append_only(tmp_path, entry, monkeypatch):
    path = tmp_path / 'entry.json'; path.write_text(json.dumps(entry))
    import sys
    monkeypatch.setattr(sys, 'argv', ['org', 'record', '--root', str(tmp_path), '--entry', str(path)])
    org.main()
    before = (tmp_path / 'PROMPT_LOG.jsonl').read_bytes()
    with pytest.raises(ValueError, match='Duplicate'): org.main()
    assert (tmp_path / 'PROMPT_LOG.jsonl').read_bytes() == before


@pytest.mark.parametrize('with_raster', [True, False])
def test_shared_install_only_selects_existing_extras(tmp_path, monkeypatch, with_raster):
    spec = importlib.util.spec_from_file_location('shared_check', Path(__file__).parents[1] / 'automation/repository_check.py')
    checker = importlib.util.module_from_spec(spec); spec.loader.exec_module(checker)
    extra = 'elmfire = []\n' if with_raster else ''
    (tmp_path / 'pyproject.toml').write_text('[project.optional-dependencies]\ndev = []\n' + extra)
    calls = []
    monkeypatch.setattr(checker.subprocess, 'run', lambda command, **kw: calls.append(command))
    import sys
    monkeypatch.setattr(sys, 'argv', ['check', '--root', str(tmp_path), '--install-only'])
    checker.main()
    assert len(calls) == 2
    assert calls[1][1].endswith('check_rules_reference.py')
    assert calls[0][-1] == ('.[dev,elmfire]' if with_raster else '.[dev]')
