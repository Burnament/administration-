"""Run the same quality checks from the admin-owned reusable workflow."""
import argparse
from pathlib import Path
import subprocess
import sys
import tomllib


def main():
    p = argparse.ArgumentParser(); p.add_argument('--root', default='.'); p.add_argument('--install-only', action='store_true'); args = p.parse_args()
    root = Path(args.root).resolve()
    project = tomllib.loads((root / 'pyproject.toml').read_text())
    extras = project.get('project', {}).get('optional-dependencies', {})
    selected = [x for x in ['dev', 'elmfire'] if x in extras]
    package = '.[' + ','.join(selected) + ']' if selected else '.'
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-e', package], cwd=root, check=True)
    subprocess.run([sys.executable, str(Path(__file__).with_name('check_rules_reference.py')), '--root', str(root)], check=True)
    if args.install_only:
        return
    for command in [[sys.executable, str(Path(__file__).with_name('org.py')), 'validate', '--root', str(root)],
                    [sys.executable, '-m', 'pytest'],
                    [sys.executable, '-m', 'mkdocs', 'build', '--strict']]:
        subprocess.run(command, cwd=root, check=True)
    if (root / 'config/scoring.json').is_file():
        subprocess.run([sys.executable, '-m', 'burnament_analytics.scoring', 'check-site'], cwd=root, check=True)


if __name__ == '__main__': main()
