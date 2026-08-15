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
