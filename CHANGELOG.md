# Changelog

## Project Scaffolding Script

### Added
- `scripts/create_project.py` — copies this template into a target directory, fills `PROJECT.md`'s name, runs `git init` + initial commit, and validates the result
- `make new-project TARGET=... NAME=...`

### Changed
- `docs/guide/05-quickstart-new-project.md`, `README.md` — document the automated path alongside the manual one

## Claude Code Optimization

### Added
- `.claude/commands/` — `/spec`, `/ticket`, `/adr`, `/feature`, `/bugfix`, `/impact-review`, `/validate`
- `.claude/agents/checker.md` — Checker Node as a real subagent
- `.claude/settings.json` — allow-lists this repo's own validation and read-only git commands
- `.mcp.json.example` — placeholder wiring for a structural-memory MCP server
- `docs/guide/23-using-claude-code.md`
- `docs/examples/account-lockout/` — filled-out spec, ADR and tracer-bullet tickets
- `docs/guide/` — the former single `README.md` split by topic, with an index
- `.github/workflows/validate.yml`, `LICENSE`

### Changed
- `CLAUDE.md` — added a pointer section to the new Claude Code tooling
- `scripts/validate_project.py` — YAML syntax checks, router-provider consistency, unresolved-placeholder detection
- `README.md` — trimmed to an entry point pointing at `docs/guide/`

## Context Fabric / Structural Memory

### Added
- `AI_ARCHITECTURE.md`
- AI Context Fabric
- retrieval routing and freshness policy
- `codebase-memory-mcp` as Live Structural Code Memory
- token-efficient code retrieval policy
- Graphify re-scoped as Cross-Source Project Knowledge Graph
- code-impact-review workflow
- Context Fabric private evals
- ADR-0002
- MCP/index security requirements

### Changed
- `AGENTS.md`, `CLAUDE.md`, `AI_PRINCIPLES.md`
- feature-delivery workflow
- RTK and LLM Wiki roles clarified
- Definition of Done
- eval dimensions and contribution flow

### Architectural distinction
- Workflow DAG = how work executes.
- Structural Code Graph = how current code is connected.
- Project Knowledge Graph = how heterogeneous project knowledge is connected.
