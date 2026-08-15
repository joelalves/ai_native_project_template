[← Back to examples index](../README.md)

# Example: Account Lockout

A fully filled-out walkthrough of the feature lifecycle described in [docs/guide/07-building-a-feature.md](../../guide/07-building-a-feature.md) and exercised end to end in [docs/guide/21-first-exercise.md](../../guide/21-first-exercise.md).

**This is illustrative only.** There is no `src/` implementation behind it — this template ships no application code. What's real here is the *shape* of the artifacts: a completed spec using `docs/specs/TEMPLATE.md`, an ADR using `docs/adr/0000-template.md`, and four tracer-bullet tickets using `docs/tickets/TEMPLATE.md`, wired together with genuine (not sequencing-for-convenience) dependencies. Copy the structure, not the domain.

## Artifacts

- [spec.md](spec.md) — the agreed behavior and acceptance criteria
- [adr-lockout-counter-scope.md](adr-lockout-counter-scope.md) — the one durable decision this feature forced (per-account vs. per-IP counters)
- [tickets/](tickets/) — four bounded work units

## The dependency graph

```text
A (persistence)
│
▼
B (lockout decision) ─────┐
                           ├── D (API behavior)
C (audit event) ──────────┘
```

- **A → B**: B's decision logic reads the counter A persists — a real data dependency.
- **C has no dependency**: it only needs to emit an event when told a lockout occurred; it doesn't need A's storage shape or B's decision logic to exist yet, so it runs in parallel with A/B.
- **B, C → D**: D exposes both the lockout decision (B) and the audit trail (C) through the API, so it waits on both.

This is the concrete version of the rule in [docs/guide/07-building-a-feature.md](../../guide/07-building-a-feature.md) (Step 6 — Decompose into tracer-bullet tickets): *"Does B actually consume the output of A?"* — asked and answered for each edge above, including the one edge that does **not** exist (C does not depend on A or B).
