[← Back to guide index](README.md)

# 2. Architecture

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
                   │                         │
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
                                │
                                ▼
                             RELEASE
```

The agent retrieves context through the **AI Context Fabric**:

```text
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

