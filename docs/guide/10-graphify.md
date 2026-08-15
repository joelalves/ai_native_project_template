[← Back to guide index](README.md)

# 10. How to Use Graphify

Use Graphify for **project-level semantic relationships**.

Typical questions:

```text
Which ADRs relate to authentication?
Which specs and architecture docs mention this subsystem?
How do payment code, infrastructure, schemas and design docs connect?
Which project concepts form a subsystem/community?
```

Do not fan out the same structural code question to both Graphify and `codebase-memory-mcp` by default.

The division is:

```text
codebase-memory-mcp
→ LIVE STRUCTURAL CODE MEMORY

Graphify
→ CROSS-SOURCE PROJECT KNOWLEDGE GRAPH
```

