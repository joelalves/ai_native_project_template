[← Back to guide index](README.md)

# 12. How to Use Evals

The repository starts with:

```text
evals/
├── benchmark-suite.yaml
├── private/
│   ├── core.jsonl
│   ├── security.jsonl
│   └── context-fabric.jsonl
├── rubrics/
└── results/
```

## Public benchmarks

Use them for broad model comparison. Candidate categories in the starter configuration include:

```text
MMLU / MMLU-Pro
HellaSwag
WinoGrande
ARC
GPQA
GSM8K
TruthfulQA
```

Treat task identifiers as adapter configuration: map them to the exact evaluation harness/version you deploy.

## Private evals

These matter more for project approval.

Examples:

```text
Does the agent follow our output contract?
Does it fabricate missing source information?
Does it route structural questions to the correct tool?
Does it detect a stale code graph before blast-radius analysis?
Does it handle secrets safely?
```

## Context-efficiency experiment

A useful experiment is:

```text
A. agent + normal grep/read
B. agent + codebase-memory-mcp
C. agent + codebase-memory-mcp + RTK
```

Measure:

```text
correctness
critical failures
input tokens
tool calls
irrelevant file reads
latency
```

Do not optimize solely for tokens.

