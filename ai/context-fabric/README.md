# AI Context Fabric

Routes agents to the correct source of context with minimum unnecessary token use.

```text
AI CONTEXT FABRIC
│
├── Structural Code Memory
│   └── codebase-memory-mcp
├── Cross-Source Project Knowledge Graph
│   └── Graphify
├── Domain Memory
│   └── CONTEXT.md
├── Decision Memory
│   └── docs/adr/
├── Work Memory
│   ├── docs/specs/
│   └── docs/tickets/
└── Learned Memory
    └── wiki/
```

Goal: fetch the **smallest authoritative context set** that can answer the question or support the change.

See `RETRIEVAL_POLICY.md`, `FRESHNESS_POLICY.md`, and `routing/context-router.yaml`.

## Provider names are placeholders

`codebase-memory-mcp`, `Graphify` and `RTK` are example names for the **roles** described below (live structural code memory, cross-source project knowledge graph, token-efficient shell output) — not endorsements of, or install instructions for, specific packages. Before adopting this template, replace them with whatever MCP servers or tools you actually deploy for each role, and update `providers/` and `routing/context-router.yaml` to match. If you have no tool filling a role yet, leave that role unconfigured rather than assuming one of these names resolves to an installable package.
