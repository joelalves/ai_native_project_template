# AI-Native Engineering Architecture

## Memory / Context Layers

### Structural Memory — `codebase-memory-mcp`
Answers what symbols exist, who calls what, dependency paths, routes, implementations and likely blast radius. It is the preferred discovery mechanism before broad file reading.

### Cross-Source Project Knowledge Graph — Graphify
Connects code with architecture documentation, ADRs, specs, wiki, schemas, infrastructure and project concepts. It provides semantic/project relationships, not primary live-code truth.

### Domain Memory — `CONTEXT.md`
Canonical terminology and stable domain rules.

### Decision Memory — `docs/adr/`
Architectural rationale, alternatives and reversal cost.

### Work Memory — specs and tickets
Approved desired behavior and bounded active work.

### Learned Memory — `wiki/`
Durable operational knowledge, architecture explanations and lessons learned.

## Retrieval hierarchy

```text
exact implementation?                 → source file
exact string/literal?                 → grep/repo search
structural relationship/blast radius? → codebase-memory-mcp
cross-source architecture relation?   → Graphify
canonical term?                       → CONTEXT.md
why was this decided?                 → ADR
what should change?                   → spec
what is being worked?                 → ticket
durable accumulated knowledge?        → LLM Wiki
```

## Truth and freshness
No derived index outranks source code. Use structural retrieval to locate the seam, then read the exact source before editing or making irreversible claims.

## Token-efficiency model

```text
                 TOKEN COST
                     │
          ┌──────────┴──────────┐
          ▼                     ▼
     CODE EXPLORATION       TOOL OUTPUT
          │                     │
 codebase-memory-mcp            RTK
          │                     │
 fewer grep/read cycles     less noisy output
          └──────────┬──────────┘
                     ▼
              smaller context
```

Token optimization is subordinate to correctness and evidence.
