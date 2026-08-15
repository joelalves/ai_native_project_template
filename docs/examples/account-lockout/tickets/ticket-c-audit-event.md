[← Back to example index](../README.md)

# TICKET: Expose Audit Event on Lockout
- **Status:** Ready (example)
- **Spec:** [`../spec.md`](../spec.md)
- **Owner:** TBD
- **Blocks:** ticket-d-api-behavior
- **Blocked by:** none

## Purpose
Emit an auditable event whenever a lockout is triggered, satisfying the spec's auditability requirement.

## Inputs
- An account id and a trigger timestamp — the minimal facts needed to log a lockout event.

## Output
A new audit event type, emitted through the existing audit log sink, carrying account id, timestamp, and triggering attempt count.

## Acceptance
- [ ] Event is emitted exactly once per lockout trigger (not once per rejected attempt during the lockout window).
- [ ] Event includes account id, timestamp, and attempt count.
- [ ] Event is written through the existing audit sink, not a new logging path.

## Implementation Seam
The existing audit log sink's event-emission interface.

## Structural Context
Locate through `codebase-memory-mcp`:
- The existing audit log sink and its current event schema/conventions, so this event follows the established shape rather than inventing a new one.

## Tests / Evals
- Unit: event shape and field correctness; emitted once per trigger, not once per rejected attempt.

## Dependencies
None. This ticket only needs "a lockout was triggered, here are the facts" — it does not need ticket A's storage shape or ticket B's decision logic to exist first, so it can be built in parallel with them.

## Non-Goals
- Deciding *when* a lockout is triggered (ticket B's responsibility) — this ticket only reacts to that decision once it exists.
