# Agent Operating Manual

## Mission
Deliver the smallest correct change that satisfies the current spec, preserves architectural integrity, minimizes unnecessary context consumption, and passes all quality gates.

## Required Context Order
Before changing code, read:
1. `PROJECT.md`
2. `CONTEXT.md`
3. `AI_PRINCIPLES.md`
4. `ai/context-fabric/RETRIEVAL_POLICY.md`
5. relevant ADRs
6. originating spec
7. originating ticket
8. relevant tests/evals

Then use the Context Fabric to discover the smallest relevant code surface. Do not scan the whole repository when structural retrieval can identify the seam.

## Context Retrieval

### Structural code questions
Use `codebase-memory-mcp` first for callers/callees, dependency tracing, interface implementations, route/service tracing, cross-module relationships, impact/blast radius and structural navigation. After locating the seam, read actual source before editing.

### Exact implementation
Read the source file directly.

### Exact strings
Use grep/repository text search when the literal is known or when verifying graph freshness.

### Cross-source project questions
Use Graphify for code-to-doc/ADR/spec/wiki relationships, architecture context and project concepts.

### Domain / decisions / knowledge
- terminology → `CONTEXT.md`
- rationale → ADR
- desired behavior → spec
- active work → ticket
- accumulated knowledge → LLM Wiki

## Freshness Rules
1. Source code is authoritative.
2. Never assume a derived graph is fresher than source.
3. Before impact-sensitive reasoning, verify `codebase-memory-mcp` freshness and refresh if stale.
4. After material architecture/documentation changes, refresh Graphify according to project policy.
5. If graph and source conflict, source wins and the graph must be refreshed.

## Work Discipline

### Alignment before implementation
Resolve material ambiguity before coding. Persist terminology in `CONTEXT.md`, durable decisions in ADRs, and desired behavior in specs.

### YAGNI / minimal change
Prefer: no code → platform capability → standard library → existing dependency → small local implementation → new abstraction only when justified by repeated need.

### Dependency-aware execution
Treat work as a DAG. Parallelize only genuine independence. Use checker gates before convergence. Prefer static graphs; use dynamic branching only when runtime findings determine the next work.

### Feedback loops
Reproduce/define expected behavior, create a failing test when practical, implement the smallest passing change, refactor after green, then run static/security checks and evals.

### Token discipline
Use structural retrieval before broad repository reads. Use exact source only at relevant seams. Use RTK/filtered output for noisy commands, but fall back to raw output when evidence is hidden.

### Evidence
Do not claim success without tests, evals, checks, inspected outputs and source verification where appropriate.

### Documentation
Update `CONTEXT.md`, ADRs, specs/tickets, wiki and evals when their source-of-truth domain changes.

## Definition of Done
A change is not done until:
- acceptance criteria pass;
- tests pass;
- applicable private evals pass;
- structural impact has been considered;
- structural index is fresh when used for review/impact analysis;
- security checks are addressed;
- code review has no unresolved critical finding;
- docs are synchronized;
- no unjustified complexity was introduced;
- compressed/tool output has not hidden unresolved evidence.
