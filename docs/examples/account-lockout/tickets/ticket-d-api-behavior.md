[← Back to example index](../README.md)

# TICKET: Add API Behavior and User-Facing Error Handling
- **Status:** Ready (example)
- **Spec:** [`../spec.md`](../spec.md)
- **Owner:** TBD
- **Blocks:** none
- **Blocked by:** ticket-b-lockout-decision-logic, ticket-c-audit-event

## Purpose
Surface the lockout decision (ticket B) and its audit trail (ticket C) through the public login API, so a locked-out caller sees a distinct, correct response instead of the generic invalid-credentials error.

## Inputs
- The locked/not-locked decision and remaining-time value from ticket B.
- Confirmation that ticket C's audit event fires on the same trigger this endpoint surfaces.

## Output
A login API response that distinguishes "locked out" from "invalid credentials," without leaking whether the *account itself* exists (avoid account enumeration).

## Acceptance
- [ ] A request against a locked account returns a distinct "locked out" response, not the generic invalid-credentials response.
- [ ] The response does not reveal remaining lockout time to an unauthenticated caller (avoid giving an attacker a countdown).
- [ ] Existing invalid-credentials responses for non-locked accounts are unchanged (regression check).

## Implementation Seam
The login API handler, at the point where it currently returns the invalid-credentials response.

## Structural Context
Locate through `codebase-memory-mcp`:
- All current callers/consumers of the login API's response shape (clients, tests, docs) that a new response variant could affect.

## Tests / Evals
- Integration: locked account → distinct response; near-threshold account → unaffected.
- End-to-end: full flow — five failures, confirm locked response, wait/simulate expiry, confirm normal login resumes.
- Regression: existing login API test suite unchanged in behavior for non-locked accounts.

## Dependencies
Consumes both ticket B's decision (to know what response to return) and ticket C's audit event (to confirm the trail exists before shipping) — a genuine convergence point, not sequencing for convenience.

## Non-Goals
- Any admin-facing unlock capability — out of scope per [`../spec.md`](../spec.md), Open Decisions.
