[← Back to guide index](README.md)

# 4. Context systems and ownership

| System | Primary question | Authority |
|---|---|---|
| Source code | What is the exact implementation now? | repository |
| `codebase-memory-mcp` | What exists and how is current code structurally connected? | indexed structural graph |
| Graphify | How are code, docs, architecture and concepts related? | project knowledge graph |
| `CONTEXT.md` | What do canonical domain terms mean? | shared language |
| ADRs | Why was this durable decision made? | decision record |
| Specs | What behavior/change are we building? | approved specification |
| Tickets | What bounded work is active? | work item |
| LLM Wiki | What durable project knowledge have we learned? | curated knowledge |
| RTK | How do we suppress irrelevant terminal output? | filtered execution |

## Retrieval rule

**Do not ask every context system the same question.** Route by intent:

```text
Exact current implementation?
→ source file

Exact string?
→ grep / repository search

Who calls this?
What depends on this?
What is the blast radius?
→ codebase-memory-mcp

How is this subsystem related to docs/ADRs/specs?
→ Graphify

What does this domain term mean?
→ CONTEXT.md

Why did we choose this?
→ ADR

What should this feature do?
→ Spec

What should I implement now?
→ Ticket

What have we learned over time?
→ LLM Wiki
```

