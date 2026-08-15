# Context Retrieval Policy

| Need | First source | Verification / fallback |
|---|---|---|
| Exact current implementation | source file | tests/git |
| Exact literal/string | grep/repo search | source |
| Who calls/depends on this? | `codebase-memory-mcp` | source |
| Blast radius | `codebase-memory-mcp` | git diff + source + tests |
| Route/service/call path | `codebase-memory-mcp` | source |
| Cross-source architecture relation | Graphify | ADR/spec/wiki/source |
| Canonical domain meaning | `CONTEXT.md` | ADR/spec if needed |
| Decision rationale | ADR | related spec/wiki |
| Desired behavior | spec | ticket |
| Active work | ticket | spec |
| Durable project knowledge | wiki | originating artifact |

## Core rule
**Do not ask every context system the same question.** Route based on intent, then verify with the authoritative source when required.

### Structural retrieval pattern
```text
structural question → codebase-memory-mcp → relevant symbols/files → exact source → reason/edit
```

### Cross-source pattern
```text
architecture/project concept → Graphify → related artifacts → open authoritative artifacts
```

### Conflict resolution
Source wins on current implementation; approved spec wins on desired behavior; ADR wins on recorded rationale; `CONTEXT.md` wins on canonical terminology. Stale derived indexes are refreshed, not manually reconciled.
