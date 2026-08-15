---
description: Run a blast-radius / impact review against the current diff (ai/orchestration/workflows/code-impact-review.yaml)
allowed-tools: Bash(git diff:*), Bash(git status:*)
---

Run a code-impact review of the current working-tree diff, following `ai/orchestration/workflows/code-impact-review.yaml`:

Current diff:
!`git diff HEAD`

1. **Freshness gate** — confirm any structural-memory provider in use matches the current branch/commit; refresh if stale (`docs/guide/15-freshness-model.md`).
2. **Changed symbols** — map the diff above to affected symbols/modules.
3. **Structural blast radius** — trace callers, dependents, routes, interfaces and cross-module impact for each changed symbol.
4. **Source verification** — verify every claimed relationship against the actual source, not just a graph or search result.
5. **Coverage map** — identify which existing tests/evals already cover the affected paths, and which don't.
6. **Checker** — classify the review `PASS` / `RETRY` / `DROP` / `BLOCK` per `ai/orchestration/CHECKER_POLICY.md`. Block if impact is stale, contradictory or insufficiently covered — do not soften this to "looks fine."

This is required, not optional, for changes touching authentication, authorization, shared libraries, public interfaces, persistence models, core domain types or cross-service contracts.
