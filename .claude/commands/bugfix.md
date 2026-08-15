---
description: Run the bug-fix loop end to end (docs/guide/08-fixing-a-bug.md + ai/orchestration/workflows/bug-fix.yaml)
argument-hint: <bug description>
---

Fix this bug: $ARGUMENTS

Follow `docs/guide/08-fixing-a-bug.md` and `ai/orchestration/workflows/bug-fix.yaml`:

REPRODUCE → MINIMISE → HYPOTHESES → INSTRUMENT → ROOT-CAUSE FIX → REGRESSION TEST → IMPACT REVIEW → CODE REVIEW

Do not jump straight from "bug" to a guessed code change. Locate the affected code path using the project's structural-memory provider if configured (`docs/guide/09-codebase-memory-mcp.md`), reproduce the failure first, and leave behind either a regression test (software behavior) or a private eval addition under `evals/private/` (agent/model behavior) — see the closing rule in `docs/guide/08-fixing-a-bug.md`.
