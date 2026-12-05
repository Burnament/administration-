"""Rebuild a small source-pinned inventory; never fetch environmental data."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess


def collect(root, plan):
    root = Path(root)
    records = []
    for model, additions in plan['model_additions'].items():
        repo = root / model
        guide = repo / 'docs/model.md'
        text = guide.read_text()
        inputs = text.split('**Inputs.** ', 1)[1].split('\n', 1)[0]
        commit = subprocess.run(['git', 'rev-parse', 'HEAD'], cwd=repo, capture_output=True, text=True, check=True).stdout.strip()
        dirty = bool(subprocess.run(['git', 'status', '--porcelain'], cwd=repo, capture_output=True, text=True, check=True).stdout.strip())
        records.append(dict(model_id=model, repository='Burnament/' + model, commit=commit, dirty=dirty,
            source_path='docs/model.md', source_sha256=hashlib.sha256(guide.read_bytes()).hexdigest(),
            source_url=f'https://github.com/Burnament/{model}/blob/{commit}/docs/model.md',
            documented_inputs=inputs, required_groups=plan['common'] + additions,
            integration_status='documentation-and-contract-only; native schema confirmation required',
            curation_status='not-curated', evidence_scope='local model guide, onboarding, data policy and adapter inventory'))
    return dict(schema_version='1.0.0', status=plan['status'], models=records,
                limits='Requirements are planning groups, not complete version-specific native parameter schemas. No external data ingested.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument('--output', type=Path, default=Path('docs/data/model-input-inventory.json'))
    args = parser.parse_args()
    plan = json.loads((Path(__file__).resolve().parents[1] / 'config/data-requirements.json').read_text())
    report = collect(args.root, plan)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + '\n')
    print(f'Inventoried {len(report["models"])} model repositories; no environmental data downloaded.')
