---
description: Run the full feature-delivery lifecycle end to end (docs/guide/07-building-a-feature.md + ai/orchestration/workflows/feature-delivery.yaml)
argument-hint: <feature description>
---

Deliver this feature end to end: $ARGUMENTS

Follow `docs/guide/07-building-a-feature.md` and the node graph in `ai/orchestration/workflows/feature-delivery.yaml`, in order:

1. **Alignment** — resolve ambiguity before coding. Do not jump straight to implementation on a vague request.
2. **Spec** — follow `/spec` behavior: create or update `docs/specs/<name>.md`.
3. **Structural discovery** — query the project's structural-memory provider (see `docs/guide/09-codebase-memory-mcp.md`) to find the relevant seam; if none is configured, use targeted Grep/Glob/Read instead of a full repository scan. Then read the exact source.
4. **Tracer-bullet tickets** — follow `/ticket` behavior per bounded unit; test every proposed edge with "does this actually consume that ticket's output?"
5. **Implement with TDD/YAGNI** — failing test → smallest passing change → refactor only if justified. Prefer no new code, then platform/stdlib/existing dependency, before a new abstraction.
6. **Refresh structural memory** if a provider is configured — see `docs/guide/15-freshness-model.md`.
7. **Impact analysis** — run `/impact-review` for anything touching auth, shared libraries, public interfaces, persistence or cross-service contracts.
8. **Reviews** — security, standards, spec review as genuinely independent passes, not one vague "review the code."
9. **Checker gate** — classify as `PASS` / `RETRY` / `DROP` / `BLOCK` per `ai/orchestration/CHECKER_POLICY.md` before treating anything as final. Delegate this to the `checker` subagent when reviewing multiple parallel outputs.
10. **Tests and evals** — run what's relevant to the change, not every suite.
11. **Sync knowledge** — update `CONTEXT.md`, ADRs, specs/tickets, wiki per what actually changed.
12. **Final gate** — check against the Definition of Done in `docs/guide/16-definition-of-done.md` before calling this done.

Report which steps were skipped and why (e.g., no structural-memory provider configured) rather than silently omitting them.
