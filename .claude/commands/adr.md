---
description: Create a new ADR from docs/adr/0000-template.md with the next sequential number
argument-hint: <decision-title>
---

Create a new ADR for: $ARGUMENTS

1. List `docs/adr/` and determine the next sequential number from the existing `NNNN-*.md` files. Do not reuse or skip numbers.
2. Copy `docs/adr/0000-template.md` to `docs/adr/NNNN-<kebab-case-title>.md`.
3. Fill in Context, Decision, at least two real Alternatives Considered (genuine trade-offs, not straw men), Consequences (positive and negative), Reversal Cost and Validation.
4. If the reason for a past decision is genuinely unknown (brownfield adoption), record it as unknown rather than inventing rationale — see `docs/guide/06-quickstart-brownfield.md` (Phase 3).
5. Use `docs/examples/account-lockout/adr-lockout-counter-scope.md` as a reference for depth and tone.

Only create this ADR if the decision is durable and hard to reverse. For a small, easily-reversible choice, say so and skip the ADR — see `docs/guide/19-what-not-to-do.md`.
