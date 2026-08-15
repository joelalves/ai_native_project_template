[← Back to guide index](README.md)

# 3. The seven engineering layers

## 3.1 Requirements & Alignment

Artifacts:

```text
PROJECT.md
CONTEXT.md
docs/adr/
```

Purpose:

- define the product and constraints;
- establish shared domain language;
- resolve ambiguity before implementation;
- persist expensive or hard-to-reverse decisions.

Recommended flow:

```text
idea
 ↓
grill-with-docs / structured discovery
 ↓
shared language
 ↓
architectural decisions
 ↓
spec-ready understanding
```

## 3.2 Planning

Artifacts:

```text
docs/specs/
docs/tickets/
```

A non-trivial feature should become:

```text
SPEC
 │
 ├── behavior
 ├── scope
 ├── non-goals
 ├── security/privacy
 ├── acceptance criteria
 ├── test strategy
 └── eval strategy
       ↓
TRACER-BULLET TICKETS
```

Tickets are bounded work units, not mini-projects. An edge between tickets exists only when one ticket **actually consumes the output** of another.

## 3.3 Orchestration

Artifacts:

```text
ai/orchestration/
ai/orchestration/workflows/
```

The project models execution as a dependency graph:

```text
Ticket A ─┐
          ├── Checker ── Integration
Ticket B ─┤
          │
Ticket C ─┘
```

Independent nodes may execute in parallel. Use a **checker node** before outputs converge. Default to static, auditable DAGs. Use dynamic orchestration only when runtime discoveries genuinely determine what must happen next.

## 3.4 AI Context Fabric

Artifacts:

```text
ai/context-fabric/
├── RETRIEVAL_POLICY.md
├── FRESHNESS_POLICY.md
├── routing/
└── providers/
```

The Context Fabric determines:

- where the agent should retrieve information;
- which source is authoritative;
- whether an index must be refreshed;
- how much context should be loaded;
- when source verification is required.

The goal is **not maximum context**. The goal is:

```text
minimum sufficient
+
authoritative
+
fresh
+
task-relevant
context
```

## 3.5 Implementation & Verification

Core disciplines:

- YAGNI;
- minimal coherent diff;
- TDD where practical;
- systematic debugging;
- source verification;
- spec review;
- standards review;
- security review;
- checker gates.

## 3.6 Context & Token Efficiency

Two complementary mechanisms:

```text
CODEBASE-MEMORY-MCP
        ↓
reduces unnecessary
repository exploration
```

and:

```text
RTK
 ↓
reduces unnecessary
terminal/tool output
```

Correctness always outranks token savings.

## 3.7 Evaluation & Learning

Artifacts:

```text
evals/
tests/
wiki/
```

Tests answer:

> Does the software behave correctly?

Private evals answer:

> Does the model/agent behave correctly for this project?

Public benchmarks answer:

> How capable is this model in more general benchmark tasks?

Do not confuse these three questions.

