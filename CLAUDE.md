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
