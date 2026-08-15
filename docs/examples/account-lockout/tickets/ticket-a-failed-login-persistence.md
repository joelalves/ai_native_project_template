[← Back to example index](../README.md)

# TICKET: Add Failed-Login Persistence Behavior
- **Status:** Ready (example)
- **Spec:** [`../spec.md`](../spec.md)
- **Owner:** TBD
- **Blocks:** ticket-b-lockout-decision-logic
- **Blocked by:** none

## Purpose
Persist a failed-attempt counter and last-failure timestamp per account, so downstream logic has something to make a lockout decision from.

## Inputs
- The account identifier of a failed authentication attempt.
- The existing login persistence layer's connection/transaction boundary.

## Output
A durable record per account: failure count and timestamp of the most recent failure, incrementable on failure and resettable on success.

## Acceptance
- [ ] A failed authentication attempt increments the stored counter for that account.
- [ ] A successful authentication resets the stored counter for that account to zero.
- [ ] The record survives a process restart (durable storage, not in-memory only).
- [ ] Concurrent failed attempts on the same account do not lose increments (no lost-update race).

## Implementation Seam
`AuthService.authenticate()`, at the point where the credential check result is already known but before the result is returned to the caller.

## Structural Context
Locate through `codebase-memory-mcp` before broad file exploration:
- Current callers of `AuthService.authenticate()`.
- The existing login persistence layer (if any prior failure tracking exists, however partial).
- Existing tests covering failed login, to avoid duplicating or contradicting them.

## Tests / Evals
- Unit: increment on failure, reset on success, concurrent-increment race test.

## Dependencies
None — this is the first ticket in the chain; nothing upstream to consume.

## Non-Goals
- Making the lockout decision (that's ticket B).
- Emitting any audit event (that's ticket C).
