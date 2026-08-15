[← Back to example index](README.md)

# SPEC: Account Lockout After Repeated Failed Logins
- **Status:** Accepted (example)
- **Owner:** Example — Auth team
- **Related ADRs:** [adr-lockout-counter-scope.md](adr-lockout-counter-scope.md)
- **Related Tickets:** [ticket-a-failed-login-persistence.md](tickets/ticket-a-failed-login-persistence.md), [ticket-b-lockout-decision-logic.md](tickets/ticket-b-lockout-decision-logic.md), [ticket-c-audit-event.md](tickets/ticket-c-audit-event.md), [ticket-d-api-behavior.md](tickets/ticket-d-api-behavior.md)

## Problem
The login endpoint accepts unlimited repeated authentication attempts for a given account, making it viable to brute-force a password with no cost to the attacker.

## Scope
### In
- Locking an account after repeated failed authentication attempts.
- Automatic, time-boxed unlock.
- Resetting the failure counter on a successful login.
- An auditable event when a lockout is triggered.

### Out
- CAPTCHA or other bot-detection.
- Per-IP rate limiting (see [adr-lockout-counter-scope.md](adr-lockout-counter-scope.md) for why this is a separate concern).
- Administrator-initiated manual unlock (tracked as an open decision below, not built in this spec).
- Multi-region/distributed counter synchronization beyond a single primary datastore.

## Current Behaviour
`AuthService.authenticate()` validates credentials on every call with no memory of prior failures. A failed login and the 1000th consecutive failed login are treated identically.

## Desired Behaviour
After five consecutive failed authentication attempts on an account, further attempts are rejected for fifteen minutes without re-checking the password, even if it is correct. A successful authentication before the threshold resets the counter to zero. Each lockout trigger emits an audit event.

## Domain Model Impact
Introduces two terms that would need to be added to `CONTEXT.md` in a real adoption of this spec:
- **Failed Attempt** — one rejected authentication call for a given account.
- **Lockout Window** — the fixed period during which further attempts are rejected regardless of credential correctness.

## Interfaces / Seams
- `AuthService.authenticate()` — the seam where the lockout check must happen before credential validation.
- The login persistence layer — needs a place to store the failure counter and last-failure timestamp per account.
- The audit log sink — needs a new event type for lockout triggers.
- The login API handler — needs to surface a distinct "locked out" response instead of the generic "invalid credentials" response.

## Structural Impact Expectations
Before implementation, use `codebase-memory-mcp` to answer:
- Who calls `AuthService.authenticate()`?
- Where are authentication failures currently recorded, if anywhere?
- Which tests currently cover failed login?

See [docs/guide/07-building-a-feature.md](../../guide/07-building-a-feature.md), Step 4.

## Security & Privacy
- **Threat surface:** the public login endpoint.
- **Authorization:** none required — this check runs pre-authentication.
- **Sensitive data:** counters are keyed by account identifier, not by password or other secret material.
- **Abuse cases:** credential stuffing; an attacker deliberately triggering lockouts on victim accounts to deny them service (denial-of-service via lockout) — flagged here, not solved by this spec; mitigation would need per-source throttling in addition to this feature.
- **Auditability:** every lockout trigger produces an audit event with account id, timestamp, and triggering attempt count.

## Acceptance Criteria
- [ ] Account locks after five consecutive failed authentication attempts.
- [ ] Lockout lasts fifteen minutes.
- [ ] A successful authentication resets the failure counter.
- [ ] Lockout events are auditable.
- [ ] Existing authentication behavior does not regress for accounts that never hit the threshold.

## Test Strategy
- **Unit:** counter increment/reset logic; lockout decision logic (4 failures → not locked, 5 → locked, expiry after 15 minutes).
- **Integration:** persistence layer + decision logic wired together against a real (test) datastore.
- **End-to-end:** full login flow — fail five times, confirm lockout response, wait/simulate expiry, confirm login works again.
- **Regression:** existing successful-login and single-failed-login test suites must still pass unchanged.

## Eval Strategy
Add a case to `evals/private/core.jsonl` checking that an agent asked to extend this feature routes the "who calls `AuthService.authenticate()`?" question to `codebase-memory-mcp` first rather than grepping the repository — this is the kind of structural-routing behavior `evals/private/context-fabric.jsonl` is meant to catch regressions in.

## Rollout / Rollback
Ship behind a feature flag defaulting to off. Rollback disables lockout *enforcement* (the login endpoint stops rejecting attempts past the threshold) while leaving counter recording on, so no data is lost and re-enabling is instant. Monitor false-lockout rate (legitimate users locked out) for the first release window.

## Open Decisions
- [ ] Whether administrators need a manual-unlock path, and if so, what authorization it requires — deferred; out of scope for this spec.
