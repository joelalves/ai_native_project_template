#!/usr/bin/env python3
"""Scaffold a new project from this template.

Copies this repository (excluding VCS/build artifacts) into a target
directory, optionally fills the product name into PROJECT.md, and
initializes git with a first commit — automating the manual steps in
docs/guide/05-quickstart-new-project.md, Step 1.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path

TEMPLATE_ROOT = Path(__file__).resolve().parent.parent

EXCLUDE_DIRS = {
    '.git', '__pycache__', 'node_modules', 'dist', 'build', 'coverage',
    '.pytest_cache', '.mypy_cache', '.ruff_cache',
}
EXCLUDE_FILES = {'.DS_Store'}
EXCLUDE_SUFFIXES = {'.pyc'}


def make_ignore(include_example: bool):
    def _ignore(dir_path, names):
        ignored = {
            name for name in names
            if name in EXCLUDE_DIRS or name in EXCLUDE_FILES or Path(name).suffix in EXCLUDE_SUFFIXES
        }
        if not include_example and Path(dir_path).resolve() == TEMPLATE_ROOT / 'docs':
            ignored.add('examples')
        return ignored
    return _ignore


def set_project_name(target: Path, name: str):
    project_md = target / 'PROJECT.md'
    if not project_md.exists():
        return
    text = project_md.read_text()
    text = text.replace('- **Name:** TBD', f'- **Name:** {name}', 1)
    project_md.write_text(text)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('target', help='Directory to create the new project in (must not exist, or be empty)')
    parser.add_argument('--name', help='Product name to fill into PROJECT.md')
    parser.add_argument('--no-example', action='store_true', help='Skip copying docs/examples/')
    parser.add_argument('--no-git', action='store_true', help='Skip git init and the initial commit')
    args = parser.parse_args()

    target = Path(args.target).resolve()
    if target.exists() and any(target.iterdir()):
        print(f'error: {target} already exists and is not empty', file=sys.stderr)
        sys.exit(1)

    shutil.copytree(
        TEMPLATE_ROOT, target, dirs_exist_ok=True,
        ignore=make_ignore(include_example=not args.no_example),
    )

    # create_project.py is template-authoring machinery, not part of a
    # downstream project's own toolkit.
    (target / 'scripts' / 'create_project.py').unlink(missing_ok=True)

    if args.name:
        set_project_name(target, args.name)

    if not args.no_git:
        subprocess.run(['git', 'init'], cwd=target, check=True)
        subprocess.run(['git', 'add', '-A'], cwd=target, check=True)
        subprocess.run(
            ['git', 'commit', '-m', 'chore: initialize AI-native engineering structure from template'],
            cwd=target, check=True,
        )

    print(f'\nNew project created at {target}\n')
    result = subprocess.run([sys.executable, 'scripts/validate_project.py'], cwd=target)
    if result.returncode != 0:
        print('warning: validation failed — see output above', file=sys.stderr)
        sys.exit(result.returncode)

    print('Next: complete PROJECT.md and CONTEXT.md, then see docs/guide/05-quickstart-new-project.md, Step 2 onward.')


if __name__ == '__main__':
    main()
