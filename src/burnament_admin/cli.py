"""Dispatch pinned worker requests and pull verified artifacts back to admin."""
import argparse
import json
import shutil
import subprocess
import time
import uuid
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.parse import quote

from firebench.exchange import validate_request, verify_return
from .rules import validate_tournament


def check_request(request, registry):
    validate_request(request)
    if request['target_repository'] not in registry['model_repositories']:
        raise ValueError('Target repository is not in the admin registry')
    if request['target_commit'] == '0' * 40:
        raise ValueError('Replace the example target commit with a reviewed full commit SHA')


def gh(*args):
    return subprocess.run(['gh', *args], check=True, capture_output=True, text=True, timeout=60).stdout


def accept(request, bundle, destination, transport):
    receipt = verify_return(request, bundle)
    if request['purpose'] == 'tournament':
        manifest = json.loads((Path(bundle) / 'manifest.json').read_text())
        if (manifest['model_id'] == 'synthetic' or manifest['git_commit'] == '0' * 40
                or manifest['container_image'].endswith('0' * 64)
                or any(i['sha256'] == '0' * 64 for i in manifest['inputs'])):
            raise ValueError('Placeholder provenance is not eligible for tournament intake')
    rules_acceptance = None
    if request['purpose'] == 'tournament':
        rules_acceptance = validate_tournament(manifest, json.loads((Path(bundle) / 'review.json').read_text()))
    destination = Path(destination)
    if destination.exists():
        raise FileExistsError('Refusing to overwrite an accepted return')
    shutil.copytree(bundle, destination)
    acceptance = {'request_id': request['request_id'], 'campaign_id': request['campaign_id'],
                  'purpose': request['purpose'], 'eligible_for_analysis': request['purpose'] == 'tournament',
                  'transport': transport, 'request_sha256': receipt['request_sha256'],
                  'metrics_path': 'metrics.csv', 'receipt_path': 'receipt.json'}
    if rules_acceptance is not None: acceptance['tournament_rules'] = rules_acceptance
    (destination / 'acceptance.json').write_text(json.dumps(acceptance, indent=2) + '\n')
    return acceptance


def run(request, registry, destination, timeout_s=1800):
    check_request(request, registry)
    if Path(destination).exists():
        raise FileExistsError('Choose a fresh return directory before dispatching')
    repository = request['target_repository']
    resolved = gh('api', f'repos/{repository}/commits/{quote(request["target_ref"], safe="")}', '--jq', '.sha').strip()
    if resolved != request['target_commit']:
        raise ValueError('Worker ref does not resolve to the reviewed commit; no dispatch sent')
    correlation = uuid.uuid4().hex
    # Plain argument arrays: no request fields are evaluated by a shell.
    gh('workflow', 'run', 'tournament.yml', '--repo', repository, '--ref', request['target_ref'],
       '--raw-field', 'request_json=' + json.dumps(request, separators=(',', ':')),
       '--raw-field', 'correlation_id=' + correlation)
    deadline = time.monotonic() + timeout_s
    run_id = None
    while time.monotonic() < deadline:
        if run_id is None:
            runs = json.loads(gh('run', 'list', '--repo', repository, '--workflow', 'tournament.yml',
                                 '--event', 'workflow_dispatch', '--limit', '100',
                                 '--json', 'databaseId,displayTitle,headSha,status,conclusion'))
            matches = [r for r in runs if r['displayTitle'] == 'burnament-' + correlation]
            if len(matches) > 1:
                raise ValueError('Ambiguous worker transport run')
            if matches:
                if matches[0]['headSha'] != request['target_commit']:
                    raise ValueError('Worker workflow ref moved from the reviewed commit')
                run_id = matches[0]['databaseId']
        if run_id is not None:
            state = json.loads(gh('run', 'view', str(run_id), '--repo', repository,
                                  '--json', 'status,conclusion,headSha'))
            if state['headSha'] != request['target_commit']:
                raise ValueError('Observed worker commit differs from request')
            if state['status'] == 'completed':
                if state['conclusion'] != 'success':
                    raise RuntimeError(f'Worker run {run_id} ended: {state["conclusion"]}')
                with TemporaryDirectory() as temp:
                    gh('run', 'download', str(run_id), '--repo', repository,
                       '--name', 'burnament-' + correlation, '--dir', temp)
                    return accept(request, temp, destination, {'repository': repository, 'run_id': run_id,
                                                              'correlation_id': correlation})
        time.sleep(10)
    raise TimeoutError(f'Worker did not return before deadline; repository={repository}, run_id={run_id}, correlation={correlation}. Inspect/cancel it before retrying.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=['validate', 'run', 'accept'])
    parser.add_argument('request')
    parser.add_argument('--registry', default='config/registry.json')
    parser.add_argument('--bundle')
    parser.add_argument('--output')
    args = parser.parse_args()
    request = json.loads(Path(args.request).read_text())
    registry = json.loads(Path(args.registry).read_text())
    check_request(request, registry)
    if args.command == 'run':
        if not args.output:
            parser.error('run requires --output')
        run(request, registry, args.output)
    elif args.command == 'accept':
        if not args.bundle or not args.output:
            parser.error('accept requires --bundle and --output')
        accept(request, args.bundle, args.output, {'kind': 'local-review; no GitHub transport attestation'})


if __name__ == '__main__':
    main()
