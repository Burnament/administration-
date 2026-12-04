import json
import shutil
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest
from burnament_admin import cli
from firebench.exchange import execute

ROOT = Path(__file__).parents[1]


@pytest.fixture
def request_data():
    request = json.loads((ROOT / 'examples/request.json').read_text())
    request['target_commit'] = '1' * 40
    return request


@pytest.fixture
def registry():
    return {'model_repositories': ['Burnament/elmfire']}


@pytest.fixture
def bundle(request_data, tmp_path):
    output = tmp_path / 'worker'
    execute(request_data, ROOT, output, request_data['target_repository'], request_data['target_commit'])
    return output


def test_registry_and_placeholder_rejected(request_data, registry):
    cli.check_request(request_data, registry)
    with pytest.raises(ValueError, match='registry'):
        cli.check_request(request_data, {'model_repositories': []})
    request_data['target_commit'] = '0' * 40
    with pytest.raises(ValueError, match='example'):
        cli.check_request(request_data, registry)


def test_accept_and_no_overwrite(request_data, bundle, tmp_path):
    destination = tmp_path / 'inbox'
    result = cli.accept(request_data, bundle, destination, {'kind': 'test'})
    assert result['purpose'] == 'integration-test'
    assert result['eligible_for_analysis'] is False
    assert (destination / 'receipt.json').exists()
    with pytest.raises(FileExistsError):
        cli.accept(request_data, bundle, destination, {})


def test_tournament_placeholder_rejected(request_data, tmp_path):
    request_data['purpose'] = 'tournament'
    output = tmp_path / 'worker'
    execute(request_data, ROOT, output, request_data['target_repository'], request_data['target_commit'])
    with pytest.raises(ValueError, match='Placeholder'):
        cli.accept(request_data, output, tmp_path / 'inbox', {})


@pytest.mark.parametrize('mode', ['success', 'failure', 'moved', 'ambiguous', 'state-moved', 'timeout', 'queued'])
def test_transport(request_data, registry, bundle, tmp_path, monkeypatch, mode):
    monkeypatch.setattr(cli.uuid, 'uuid4', lambda: SimpleNamespace(hex='correlation'))
    monkeypatch.setattr(cli.time, 'sleep', lambda _: None)
    ticks = iter(range(100))
    monkeypatch.setattr(cli.time, 'monotonic', lambda: next(ticks))
    seen = []
    def fake_gh(*args):
        seen.append(args)
        if args[0] == 'api':
            return request_data['target_commit']
        if args[:2] == ('run', 'list'):
            if mode == 'timeout':
                return '[]'
            row = {'databaseId': 42, 'displayTitle': 'burnament-correlation', 'headSha': '2' * 40 if mode == 'moved' else request_data['target_commit']}
            return json.dumps([row, row] if mode == 'ambiguous' else [row])
        if args[:2] == ('run', 'view'):
            return json.dumps({'status': 'queued' if mode == 'queued' else 'completed', 'conclusion': 'failure' if mode == 'failure' else 'success', 'headSha': '2' * 40 if mode == 'state-moved' else request_data['target_commit']})
        if args[:2] == ('run', 'download'):
            shutil.copytree(bundle, args[-1], dirs_exist_ok=True)
        return ''
    monkeypatch.setattr(cli, 'gh', fake_gh)
    output = tmp_path / 'accepted'
    if mode == 'success':
        result = cli.run(request_data, registry, output, timeout_s=5)
        assert result['transport']['run_id'] == 42
        assert result['transport']['repository'] == request_data['target_repository']
        assert any(call[:2] == ('workflow', 'run') for call in seen)
    else:
        with pytest.raises((ValueError, RuntimeError, TimeoutError)):
            cli.run(request_data, registry, output, timeout_s=5)
        assert not output.exists()


def test_no_dispatch_with_existing_destination(request_data, registry, tmp_path):
    with pytest.raises(FileExistsError):
        cli.run(request_data, registry, tmp_path)


def test_gh_uses_argument_array(monkeypatch):
    def fake_run(args, **kwargs):
        assert args == ['gh', 'run', 'list']
        assert kwargs['check'] and kwargs['timeout'] == 60
        return SimpleNamespace(stdout='[]')
    monkeypatch.setattr(subprocess, 'run', fake_run)
    assert cli.gh('run', 'list') == '[]'


@pytest.mark.parametrize('command', ['validate', 'run', 'accept'])
def test_cli(request_data, registry, tmp_path, monkeypatch, command):
    request_path, registry_path = tmp_path / 'request.json', tmp_path / 'registry.json'
    request_path.write_text(json.dumps(request_data))
    registry_path.write_text(json.dumps(registry))
    monkeypatch.setattr(cli, 'run', lambda *args: None)
    monkeypatch.setattr(cli, 'accept', lambda *args: None)
    monkeypatch.setattr(sys, 'argv', ['admin', command, str(request_path), '--registry', str(registry_path), '--output', str(tmp_path / 'out'), '--bundle', 'bundle'])
    cli.main()


@pytest.mark.parametrize('command', ['run', 'accept'])
def test_cli_requires_outputs(request_data, registry, tmp_path, monkeypatch, command):
    request_path, registry_path = tmp_path / 'request.json', tmp_path / 'registry.json'
    request_path.write_text(json.dumps(request_data))
    registry_path.write_text(json.dumps(registry))
    monkeypatch.setattr(sys, 'argv', ['admin', command, str(request_path), '--registry', str(registry_path)])
    with pytest.raises(SystemExit):
        cli.main()


def test_ref_checked_before_dispatch(request_data, registry, tmp_path, monkeypatch):
    calls = []
    def fake_gh(*args):
        calls.append(args)
        return '2' * 40
    monkeypatch.setattr(cli, 'gh', fake_gh)
    with pytest.raises(ValueError, match='no dispatch'):
        cli.run(request_data, registry, tmp_path / 'inbox')
    assert len(calls) == 1 and calls[0][0] == 'api'
