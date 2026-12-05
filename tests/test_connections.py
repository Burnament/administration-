import importlib.util
import json
from pathlib import Path

ROOT=Path(__file__).parents[1]


def test_dispatch_registry_matches_model_roles():
    roles=json.loads((ROOT/'config/organization.json').read_text())['repositories']
    registered=json.loads((ROOT/'config/registry.json').read_text())['model_repositories']
    assert len(registered)==len(set(registered))
    assert set(registered)=={r['repository'] for r in roles if r['role']=='model'}


def test_connection_audit_when_all_local_checkouts_available():
    if not (ROOT.parent/'data_supply').exists():return
    spec=importlib.util.spec_from_file_location('connections',ROOT/'automation/check_connections.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    result=m.audit(ROOT.parent)
    assert result['status']=='passed',result['issues']
