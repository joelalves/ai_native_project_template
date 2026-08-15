[← Back to guide index](README.md)

# 17. Repository Structure

```text
.
├── README.md
├── PROJECT.md
├── CONTEXT.md
├── AGENTS.md
├── CLAUDE.md
├── AI_ARCHITECTURE.md
├── AI_PRINCIPLES.md
├── SECURITY.md
├── CONTRIBUTING.md
├── CHANGELOG.md
├── LICENSE
├── .mcp.json.example
│
├── .claude/
│   ├── commands/
│   │   ├── spec.md
│   │   ├── ticket.md
│   │   ├── adr.md
│   │   ├── feature.md
│   │   ├── bugfix.md
│   │   ├── impact-review.md
│   │   └── validate.md
│   ├── agents/
│   │   └── checker.md
│   └── settings.json
│
├── ai/
│   ├── context-fabric/
│   │   ├── README.md
│   │   ├── RETRIEVAL_POLICY.md
│   │   ├── FRESHNESS_POLICY.md
│   │   ├── routing/
│   │   │   └── context-router.yaml
│   │   └── providers/
│   │       ├── codebase-memory-mcp/
│   │       └── graphify/
│   │
│   ├── orchestration/
│   │   ├── CHECKER_POLICY.md
│   │   └── workflows/
│   │       ├── feature-delivery.yaml
│   │       ├── code-impact-review.yaml
│   │       ├── bug-fix.yaml
│   │       └── research-diamond.yaml
│   │
│   ├── integrations/
│   │   ├── codebase-memory-mcp/
│   │   ├── graphify/
│   │   ├── ponytail/
│   │   ├── rtk/
│   │   └── skills/
│   │
│   └── prompts/
│
├── docs/
│   ├── adr/
│   ├── specs/
│   ├── tickets/
│   ├── runbooks/
│   ├── guide/
│   └── examples/
│
├── evals/
│   ├── private/
│   ├── rubrics/
│   └── results/
│
├── wiki/
│   ├── architecture/
│   └── operations/
│
├── src/
├── tests/
└── scripts/
```

