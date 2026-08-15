# Graphify

> Placeholder provider name. See `ai/context-fabric/README.md#provider-names-are-placeholders` — swap for the actual cross-source project knowledge graph tool this project deploys.

## Role
**Cross-Source Project Knowledge Graph**

Complementary to `codebase-memory-mcp`.

Use Graphify to connect code with architecture docs, ADRs, specs, wiki, schemas, infrastructure and project concepts; discover subsystem/project relationships; and navigate semantic cross-source context.

### Division of responsibility
`codebase-memory-mcp` → current structural code relationships, impact analysis, token-efficient code exploration.

Graphify → cross-source semantic/project relationships, architecture context, code-to-doc/decision/spec links.

Refresh Graphify on architecture-changing PRs, significant documentation/ADR/spec changes, milestones or releases rather than every tiny edit if its primary role is project knowledge.

When Graphify points to an artifact, open the authoritative source before irreversible decisions.
