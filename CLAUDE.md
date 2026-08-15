# Claude / Coding-Agent Project Defaults

Use `AGENTS.md` as the authoritative operating manual.

## Context Fabric defaults
- Structural repository question → `codebase-memory-mcp` first.
- Structural retrieval locates the seam; exact source verifies it before edits.
- Graphify is for cross-source/project-semantic relationships, not primary current-code authority.
- `CONTEXT.md` defines terminology; ADRs define rationale; wiki stores durable learning.
- Verify freshness whenever impact-sensitive reasoning depends on a derived graph.

## Workflow defaults
- Model real data dependencies only.
- Nodes without dependencies are candidates for parallel execution.
- Put a checker before convergence.
- Stop dependent nodes on failure.
- Prefer static orchestration.

## Token defaults
- Avoid broad repository reading when structural retrieval can narrow context.
- Use RTK/equivalent filtering for noisy terminal output.
- Preserve exit status, actionable errors, file/line references and sufficient debugging context.

## Implementation discipline
Apply YAGNI, keep diffs small, use TDD at agreed seams, and review against standards, security boundaries and the originating spec.

## Knowledge discipline
Persistent artifacts are the system of record; chat history is not.

## Claude Code tooling in this repository
This repository ships working Claude Code tooling that operationalizes the sections above:
- `.claude/commands/` — `/spec`, `/ticket`, `/adr`, `/feature`, `/bugfix`, `/impact-review`, `/validate`.
- `.claude/agents/checker.md` — a subagent implementing the Checker Node (`ai/orchestration/CHECKER_POLICY.md`); use it before converging parallel work.
- `.claude/settings.json` — allow-lists this repo's own validation and read-only git commands.
- `.mcp.json.example` — copy to `.mcp.json` and fill in a real MCP server if you adopt one for the structural-memory role.

See `docs/guide/23-using-claude-code.md` for how these fit together.
