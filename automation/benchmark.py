"""Orchestrate local sibling checkouts; scoring stays inside analytics."""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys


def run(root, output, build_sites=False):
    root, output = Path(root).resolve(), Path(output).resolve()
    if output.exists():
        raise FileExistsError('Choose a fresh benchmark artifact directory')
    analytics, public = root / 'analytics', root / 'public_dashboard'
    for repo in (analytics, public):
        if not (repo / 'pyproject.toml').is_file():
            raise ValueError(f'Missing checkout: {repo.name}')
    output.mkdir(parents=True)
    registry=json.loads((Path(__file__).resolve().parents[1]/'config/organization.json').read_text())
    model_names=[r['name'] for r in registry['repositories'] if r['role']=='model']
    if all((root/name/'config/native.json').is_file() for name in model_names):
        subprocess.run([sys.executable,str(Path(__file__).with_name('collect_native.py')),'--root',str(root),
                        '--output',str(analytics/'evidence/native-readiness.json')],check=True)
    def command(repo, *args):
        env = dict(os.environ, PYTHONPATH=str(repo / 'src'))
        subprocess.run([sys.executable, *args], cwd=repo, env=env, check=True)
    command(analytics, '-m', 'burnament_analytics.scoring', 'publish')
    command(analytics, '-m', 'burnament_analytics.scoring', 'check-site')
    command(analytics, '-m', 'burnament_analytics.historical')
    command(analytics, '-m', 'burnament_analytics.efficiency')
    command(analytics, '-m', 'burnament_analytics.extremes')
    spec = importlib.util.spec_from_file_location('benchmark_public', public / 'automation/import_public.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    # Use the local analytics export explicitly, never a stale hosted score.
    scores = module.valid('scores', json.loads((analytics / 'docs/scores/report.json').read_text()))
    content = json.dumps(scores, sort_keys=True, indent=2) + '\n'
    (public / 'docs/data/scores.json').write_text(content)
    info = dict(source=module.SOURCES['scores'], state='local-preview', fetched_at=None,
                sha256=hashlib.sha256(content.encode()).hexdigest())
    provenance_path = public / 'docs/data/provenance.json'
    provenance = json.loads(provenance_path.read_text())
    provenance['scores'] = info
    provenance_path.write_text(json.dumps(provenance, indent=2) + '\n')
    module.render_scores(scores, info, public / 'docs')
    module.import_historical(public, local=analytics / 'docs/scores/historical.json')
    module.import_efficiency(public, local=analytics / 'docs/scores/efficiency.json')
    module.import_extremes(public, local=analytics / 'docs/scores/extremes.json')
    if build_sites:
        for repo in (analytics, public):
            command(repo, '-m', 'mkdocs', 'build', '--strict', '--site-dir', str(output / repo.name))
    repos = {}
    for repo in (Path(__file__).resolve().parents[1], analytics, public):
        def git(*args):
            return subprocess.run(['git', *args], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
        repos[repo.name] = dict(commit=git('rev-parse', 'HEAD'), dirty=bool(git('status', '--porcelain')))
    manifest = dict(schema_version='1.0.0', source_state='local-preview', repositories=repos,
                    scaling_sha256=hashlib.sha256((analytics / 'docs/scores/report.json').read_bytes()).hexdigest(),
                    historical_sha256=hashlib.sha256((analytics / 'docs/scores/historical.json').read_bytes()).hexdigest(),
                    efficiency_sha256=hashlib.sha256((analytics / 'docs/scores/efficiency.json').read_bytes()).hexdigest(),
                    extremes_sha256=hashlib.sha256((analytics / 'docs/scores/extremes.json').read_bytes()).hexdigest(),
                    deployed=False)
    (output / 'manifest.json').write_text(json.dumps(manifest, indent=2) + '\n')
    return manifest


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--build-sites', action='store_true')
    args = parser.parse_args()
    print(json.dumps(run(args.root, args.output, args.build_sites), indent=2))
