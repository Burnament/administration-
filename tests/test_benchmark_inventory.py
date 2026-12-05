import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]


def module(name):
    spec = importlib.util.spec_from_file_location(name, ROOT / 'automation' / (name + '.py'))
    value = importlib.util.module_from_spec(spec); spec.loader.exec_module(value)
    return value


def test_benchmark_refuses_reuse_and_missing_checkouts(tmp_path):
    benchmark = module('benchmark')
    existing = tmp_path / 'existing'; existing.mkdir()
    with pytest.raises(FileExistsError): benchmark.run(tmp_path, existing)
    with pytest.raises(ValueError, match='Missing checkout'): benchmark.run(tmp_path, tmp_path / 'out')
    assert not (tmp_path / 'out').exists()


def test_inventory_preserves_inputs_and_lineage(tmp_path, monkeypatch):
    inventory = module('inventory_model_data')
    docs = tmp_path / 'example/docs'; docs.mkdir(parents=True)
    (docs / 'model.md').write_text('# Example\n**Inputs.** A timed ignition and terrain.\n')
    class Result:
        stdout = '1' * 40
    def git(args, **kwargs):
        result = Result(); result.stdout = '' if 'status' in args else '1'*40
        return result
    monkeypatch.setattr(inventory.subprocess, 'run', git)
    report = inventory.collect(tmp_path, dict(status='plan', common=['terrain'], model_additions=dict(example=['ignition'])))
    model = report['models'][0]
    assert model['documented_inputs'] == 'A timed ignition and terrain.'
    assert model['required_groups'] == ['terrain', 'ignition']
    assert len(model['source_sha256']) == 64 and not model['dirty']
    assert '/blob/' + '1'*40 in model['source_url']


def test_inventory_covers_registered_models():
    registry = json.loads((ROOT / 'config/organization.json').read_text())
    plan = json.loads((ROOT / 'config/data-requirements.json').read_text())
    assert set(plan['model_additions']) == {r['name'] for r in registry['repositories'] if r['role'] == 'model'}
