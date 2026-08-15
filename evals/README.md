# LLM / Agent Evaluation

## 1. Public benchmark baseline
Use maintained evaluation harnesses for broad reasoning, commonsense, science, math and truthfulness. Public benchmark scores alone never approve a model for this project.

## 2. Private project evals
Track correctness, instruction following, structured output, hallucination, security behavior, tool-use correctness, code-change quality, cost and latency.

## 3. Context-Fabric evals
Track structural-query correctness, freshness failures detected, relevant files located, irrelevant file reads avoided, total tool calls, total input/context tokens, time-to-first-relevant-source and regression rate versus direct source exploration.

### Token-efficiency experiment
Compare:
A. normal grep/read exploration;
B. `codebase-memory-mcp` first;
C. `codebase-memory-mcp` + RTK.

Never accept a lower-token configuration if correctness or critical-failure rate regresses.
