[← Back to guide index](README.md)

# 6. Quick Start — Existing / Brownfield Project

Do not immediately dump the entire existing repository into the agent context.

Use this sequence.

## Phase 1 — Establish project identity

Create or complete:

```text
PROJECT.md
CONTEXT.md
```

Capture what is already true. Do not redesign the product while documenting it.

## Phase 2 — Index the existing codebase

Configure `codebase-memory-mcp` and build the structural view before asking the agent to explain the architecture.

Use structural queries to discover:

- main entry points;
- important modules;
- interfaces;
- high fan-in/fan-out components;
- route/service paths;
- persistence boundaries;
- shared libraries;
- test locations.

Then verify important findings against source.

## Phase 3 — Document architecture incrementally

Start with:

```text
wiki/architecture/system.md
```

Document:

- main components;
- trust boundaries;
- critical data flows;
- external systems;
- major failure modes.

Create ADRs only for decisions that are known or newly made. Do not fabricate historical rationale.

If the reason for an old choice is unknown, record it as unknown rather than inventing it.

## Phase 4 — Build the project knowledge graph

Once core project documents exist, configure Graphify to connect:

```text
code
+
architecture docs
+
ADRs
+
specs
+
wiki
```

The structural index tells the agent **what exists**. The project graph helps explain **how heterogeneous project knowledge relates**.

## Phase 5 — Baseline tests and evals

Before large AI-driven changes, establish a baseline:

```text
existing tests
+
security checks
+
private evals
+
selected public benchmark baseline
```

This lets you distinguish “the agent changed something” from “the system actually improved.”

