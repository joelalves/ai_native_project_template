#!/usr/bin/env python3
from pathlib import Path
import re
import sys

PROJECT_MD = 'PROJECT.md'
CONTEXT_MD = 'CONTEXT.md'

REQUIRED = [
    PROJECT_MD, CONTEXT_MD, 'AGENTS.md', 'AI_PRINCIPLES.md', 'AI_ARCHITECTURE.md',
    'docs/adr', 'docs/specs', 'docs/tickets', 'wiki', 'evals',
    'ai/orchestration', 'ai/context-fabric',
    'ai/context-fabric/RETRIEVAL_POLICY.md', 'ai/context-fabric/FRESHNESS_POLICY.md',
    'ai/context-fabric/providers/codebase-memory-mcp', 'ai/context-fabric/providers/graphify',
]

WORKFLOWS_DIR = Path('ai/orchestration/workflows')
ROUTER_FILE = Path('ai/context-fabric/routing/context-router.yaml')
PROVIDERS_DIR = Path('ai/context-fabric/providers')

# Router "primary" values that resolve to an artifact/convention rather than a
# ai/context-fabric/providers/<name> directory.
NON_PROVIDER_PRIMARIES = {
    'source', 'repository_text_search',
    CONTEXT_MD, 'docs/adr', 'docs/specs', 'docs/tickets', 'wiki',
}


def check_required_paths():
    return [p for p in REQUIRED if not Path(p).exists()]


def _yaml_files():
    files = sorted(WORKFLOWS_DIR.glob('*.yaml')) if WORKFLOWS_DIR.exists() else []
    if ROUTER_FILE.exists():
        files.append(ROUTER_FILE)
    return files


def check_yaml_syntax():
    """Parse every workflow/router YAML file. Skipped (with a warning) if PyYAML isn't installed."""
    try:
        import yaml
    except ImportError:
        print('warning: PyYAML not installed — skipping YAML syntax/router checks '
              '(pip install pyyaml for full validation)', file=sys.stderr)
        return [], None

    errors = []
    parsed = {}
    for path in _yaml_files():
        try:
            parsed[path] = yaml.safe_load(path.read_text())
        except yaml.YAMLError as e:
            errors.append(f'{path}: invalid YAML: {e}')
    return errors, parsed


def check_router_providers(parsed):
    """Every route's `primary` must resolve to a known provider dir or a recognized non-provider artifact."""
    if not parsed or ROUTER_FILE not in parsed or parsed[ROUTER_FILE] is None:
        return []

    known_providers = {p.name for p in PROVIDERS_DIR.iterdir() if p.is_dir()} if PROVIDERS_DIR.exists() else set()
    allowed = known_providers | NON_PROVIDER_PRIMARIES

    errors = []
    routes = (parsed[ROUTER_FILE] or {}).get('routes', {}) or {}
    for route_name, route in routes.items():
        primary = route.get('primary') if isinstance(route, dict) else None
        if primary and primary not in allowed:
            errors.append(
                f'{ROUTER_FILE}: route "{route_name}" references unknown primary "{primary}" '
                f'(not in ai/context-fabric/providers/ and not a recognized artifact)'
            )
    return errors


def check_unresolved_placeholders():
    """PROJECT.md/CONTEXT.md are allowed to be all-TBD only while PROJECT.md Status is Discovery/unset."""
    project_md = Path(PROJECT_MD)
    if not project_md.exists():
        return []

    match = re.search(r'\*\*Status:\*\*\s*(.+)', project_md.read_text())
    status = match.group(1).strip() if match else ''
    if not status or status.lower() == 'discovery':
        return []

    errors = []
    for path in (project_md, Path(CONTEXT_MD)):
        if not path.exists():
            continue
        for lineno, line in enumerate(path.read_text().splitlines(), 1):
            if 'TBD' in line:
                errors.append(f'{path}:{lineno}: unresolved "TBD" (Status is "{status}", past Discovery)')
    return errors


def main():
    problems = []

    missing = check_required_paths()
    if missing:
        problems.append('Missing required project artifacts:\n' + '\n'.join(f'- {m}' for m in missing))

    yaml_errors, parsed = check_yaml_syntax()
    if yaml_errors:
        problems.append('Invalid workflow/router YAML:\n' + '\n'.join(f'- {e}' for e in yaml_errors))

    router_errors = check_router_providers(parsed)
    if router_errors:
        problems.append('Context router provider references:\n' + '\n'.join(f'- {e}' for e in router_errors))

    placeholder_errors = check_unresolved_placeholders()
    if placeholder_errors:
        problems.append('Unresolved placeholders:\n' + '\n'.join(f'- {e}' for e in placeholder_errors))

    if problems:
        print('\n\n'.join(problems))
        sys.exit(1)

    print('AI-native project structure V2: OK')


if __name__ == '__main__':
    main()
