[← Back to guide index](README.md)

# 15. Freshness Model

Derived graphs are accelerators, not authority.

## Source code

Always authoritative for current implementation.

## `codebase-memory-mcp`

Expected to operate as live/incremental structural memory.

Check freshness after:

```text
branch switch
large rebase
bulk refactor
major code generation
graph/source conflict
```

Require a fresh index before important blast-radius analysis, security impact review, release impact review and architecture-changing review.

## Graphify

Can operate on a slower lifecycle.

Typical refresh triggers:

```text
architecture-changing PR
important ADR/spec update
milestone
release
significant documentation update
```

