# AI-Native Engineering Project Template — V2

Professional repository scaffold for software developed with AI coding agents.

V2 introduces a formal **AI Context Fabric** and makes `codebase-memory-mcp` a first-class component for **Live Structural Code Memory + Token-Efficient Code Retrieval**. Graphify remains complementary as the **Cross-Source Project Knowledge Graph**, while RTK handles **Token-Efficient Shell/Tool Output**.

## Architecture

```text
                         HUMAN / TEAM
                              │
                              ▼
                      REQUIREMENT / IDEA
                              │
                              ▼
                       ALIGNMENT LAYER
                       grill-with-docs
                              │
                 ┌────────────┴────────────┐
                 ▼                         ▼
            CONTEXT.md                    ADRs
                 └────────────┬────────────┘
                              ▼
                            SPEC
                              │
                              ▼
                           TICKETS
                              │
                              ▼
                   WORKFLOW DEPENDENCY DAG
                              │
                  ┌───────────┼───────────┐
                  ▼           ▼           ▼
               NODE A      NODE B      NODE C
                  │           │           │
               YAGNI        YAGNI       YAGNI
                  │           │           │
                 TDD         TDD         TDD
                  └───────────┼───────────┘
                              ▼
                         CHECKER NODE
                              │
                              ▼
                         INTEGRATION
                              │
            ┌─────────────────┼─────────────────┐
            ▼                 ▼                 ▼
      SECURITY REVIEW   STANDARDS REVIEW    SPEC REVIEW
            └─────────────────┼─────────────────┘
                              ▼
                            EVALS
                              │
                              ▼
                         FINAL GATE

                    AI CONTEXT FABRIC
                            │
          ┌─────────────────┼──────────────────┐
          ▼                 ▼                  ▼
 CODEBASE-MEMORY-MCP     GRAPHIFY           LLM WIKI
 Structural Memory      Project KG        Learned Memory
 Token-Efficient        Cross-source      Durable knowledge
 Code Retrieval         semantics
          │                 │                  │
          └─────────────────┼──────────────────┘
                            ▼
                         AI AGENT
                            │
                     ┌──────┴──────┐
                     ▼             ▼
                 SOURCE CODE      RTK
                                Shell token
                                 efficiency
```

## Seven engineering layers

1. **Requirements & Alignment** — `PROJECT.md`, `CONTEXT.md`, ADRs, grilling/domain modeling.
2. **Planning** — specs, tracer-bullet tickets, acceptance criteria.
3. **Orchestration** — dependency DAGs, parallel nodes, checker nodes, convergence gates.
4. **AI Context Fabric** — structural memory, project knowledge graph, wiki, routing and freshness.
5. **Implementation & Verification** — YAGNI, TDD, debugging, spec/standards/security review.
6. **Context & Token Efficiency** — `codebase-memory-mcp` for code exploration; RTK for shell output.
7. **Evaluation & Learning** — public benchmarks, private evals, context-fabric evals and lessons learned.

## Context systems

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

## Golden path

```text
Idea → grill-with-docs → CONTEXT/ADRs → spec → tickets → dependency DAG
     → structural retrieval → exact source verification → implementation
     → structural freshness → blast-radius analysis → reviews → evals
     → docs/wiki sync → final gate
```

## Start here
1. Complete `PROJECT.md`.
2. Establish shared language in `CONTEXT.md`.
3. Read `AGENTS.md`, `AI_PRINCIPLES.md`, and `ai/context-fabric/RETRIEVAL_POLICY.md`.
4. Configure `codebase-memory-mcp` for project-scoped indexing.
5. Configure Graphify for cross-source/project-knowledge retrieval.
6. Record hard-to-reverse decisions in `docs/adr/`.
7. Create a spec and tracer-bullet tickets.
8. Model real dependencies in `ai/orchestration/workflows/`.
9. Run tests + private evals.
10. Promote durable findings to the wiki.
