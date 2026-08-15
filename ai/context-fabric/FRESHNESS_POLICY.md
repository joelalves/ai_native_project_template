# Context Freshness Policy

## `codebase-memory-mcp`
Treat as live/incrementally refreshed structural memory.

Freshness checks are required after branch switches, large rebases, bulk refactors, before material blast-radius analysis, when graph results conflict with source, and before release-impact review if the graph informed the review.

If stale: stop impact-sensitive reasoning → refresh/reindex → repeat structural query → verify critical paths against source.

## Graphify
Treat as cross-source project knowledge refreshed on a slower lifecycle: architecture-changing PRs, significant ADR/spec/wiki updates, milestones or releases.

## LLM Wiki
Update only when durable validated knowledge changes. Do not promote unverified agent hypotheses.

## Metadata
Adapters should record, where possible: last index time, indexed commit/branch, provider version, scope and indexing mode.

**Golden rule:** a stale graph is a discovery aid, never evidence for a final claim.
