---
description: Create a new spec from docs/specs/TEMPLATE.md and align on scope before any implementation
argument-hint: <feature-or-change-name>
---

Create a new spec for: $ARGUMENTS

Follow `docs/guide/07-building-a-feature.md` (Steps 1–3) and `AGENTS.md` → Work Discipline → Alignment before implementation.

1. Do not start from the template blank. First resolve material ambiguity with the user — scope, edge cases, security/privacy implications, what "done" means. See Step 2 of the guide for the kind of questions to ask.
2. Persist resolved terminology into `CONTEXT.md` if new canonical terms emerge. Persist any durable architectural decision into a new ADR (`/adr`) rather than burying it inside the spec.
3. Copy `docs/specs/TEMPLATE.md` to `docs/specs/<kebab-case-name>.md` and fill in every section. Do not leave `TBD` in a section you already have enough information to complete.
4. Use `docs/examples/account-lockout/spec.md` as a reference for what a fully filled-out spec looks like.
5. Acceptance criteria must be concrete and testable — not "works correctly."

Stop and ask the user before writing the spec if scope, non-goals or security/privacy requirements are still ambiguous.
