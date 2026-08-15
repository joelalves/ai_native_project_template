---
description: Create a tracer-bullet ticket from docs/tickets/TEMPLATE.md with real dependencies only
argument-hint: <ticket-name> [spec-path]
---

Create a new ticket for: $ARGUMENTS

Follow `docs/guide/07-building-a-feature.md` (Step 6) and `CONTEXT.md`'s definition of "Edge" — a dependency exists only when this ticket **actually consumes the output** of another ticket, not merely because it happens to come later.

1. Copy `docs/tickets/TEMPLATE.md` to `docs/tickets/<kebab-case-name>.md`.
2. Fill in Purpose, Inputs, Output and Acceptance as one bounded vertical slice, not a mini-project.
3. Under "Structural Context," name the specific symbols/modules/routes to locate via structural retrieval before broad file exploration — see `docs/guide/09-codebase-memory-mcp.md`.
4. Under "Dependencies," list only tickets whose output this ticket actually reads. If none, say so explicitly — that marks the ticket as parallelizable.
5. Use `docs/examples/account-lockout/tickets/` as a reference: `ticket-c-audit-event.md` for a correctly *independent* ticket, `ticket-b-lockout-decision-logic.md` for a genuine dependency.
