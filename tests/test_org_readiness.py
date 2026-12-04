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
