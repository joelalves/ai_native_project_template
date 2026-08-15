[← Back to example index](../README.md)

# TICKET: Add Lockout Decision Logic
- **Status:** Ready (example)
- **Spec:** [`../spec.md`](../spec.md)
- **Owner:** TBD
- **Blocks:** ticket-d-api-behavior
- **Blocked by:** ticket-a-failed-login-persistence

## Purpose
Turn the raw failure counter from ticket A into a locked/not-locked decision, applying the threshold and time window from the spec.

## Inputs
- The failure count and last-failure timestamp persisted in ticket A.
- The spec's threshold (five attempts) and window (fifteen minutes) — see [`../spec.md`](../spec.md), Desired Behaviour.

## Output
A pure decision function: given an account's stored counter state and the current time, returns whether the account is currently locked, and how long remains if so.

## Acceptance
- [ ] Four consecutive failures → not locked.
- [ ] Five consecutive failures → locked.
- [ ] A successful login between failures resets the count to zero (verified via ticket A's reset behavior).
- [ ] A lockout expires automatically fifteen minutes after the fifth failure, with no separate unlock action required.

## Implementation Seam
A new decision function called from `AuthService.authenticate()` immediately after reading the ticket-A counter state, before credential validation runs.

## Structural Context
Locate through `codebase-memory-mcp`:
- Confirm no existing rate-limiting/lockout logic already exists elsewhere in the auth path that this would duplicate or conflict with.

## Tests / Evals
- Unit: the four table cases in Acceptance above, plus a boundary test at exactly fifteen minutes.

## Dependencies
Consumes ticket A's persisted counter state directly — this is a real data dependency, not a sequencing convenience.

## Non-Goals
- Storage/persistence mechanics (ticket A's responsibility).
- Emitting the audit event (ticket C).
- The HTTP-level response shape (ticket D).
