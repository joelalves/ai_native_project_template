# codebase-memory-mcp

> Placeholder provider name. See `ai/context-fabric/README.md#provider-names-are-placeholders` — swap for the actual live-structural-code tool this project deploys.

## Role
**Live Structural Code Memory + Token-Efficient Code Retrieval**

Preferred structural lookup layer for the current codebase.

## Responsibilities
- persistent structural indexing;
- symbol discovery;
- callers/callees;
- dependency/import relationships;
- route/service tracing;
- cross-module navigation;
- impact/blast-radius analysis;
- reducing repeated grep/read exploration.

## Preferred pattern
```text
question → structural query → small relevant symbol/file set → exact source reads → implementation/review
```

## Not responsible for
- exact source truth;
- tests;
- domain glossary;
- decision rationale;
- LLM Wiki;
- workflow DAG.

## Index lifecycle
Use live/incremental indexing where operationally appropriate. Refresh/rebuild after branch changes, bulk refactors, large rebases or graph/source conflicts.

## Token-efficiency metrics
Measure file reads avoided, repo-search calls avoided, structural-query tokens, total input/context tokens, latency and correctness. Never optimize token count in isolation.

## Security
Scope indexing to intended repositories; exclude secrets/unrelated directories; pin/audit provider versions; document filesystem/process permissions and index storage.
