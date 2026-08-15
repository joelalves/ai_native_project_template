[← Back to example index](README.md)

# ADR-EXAMPLE: Track Lockout Counters Per Account, Not Per IP
- **Status:** Accepted (example)
- **Date:** 2026-08-15
- **Owners:** Example — Auth team

> This ADR is part of the [account-lockout worked example](README.md). It is illustrative, not a real decision for this repository, and is intentionally kept out of `docs/adr/` so it is never mistaken for one.

## Context
The lockout counter in [spec.md](spec.md) needs a key: what identifies "repeated failures" as belonging to the same attacker? The two obvious choices are the account being targeted and the source IP address making the attempts.

## Decision
Key the failed-attempt counter by account id.

## Alternatives Considered
### Option A — Per-IP counter
Pros:
- Can also throttle credential-stuffing sweeps across many accounts from one source.
Cons:
- False lockouts for legitimate users sharing an IP (corporate NAT, mobile carrier CGNAT).
- Trivially evaded by rotating source IPs.
- Requires IP as a first-class field in the login path even where it isn't otherwise needed.

### Option B — Per-account counter (chosen)
Pros:
- Simple: one counter, one key, matches how the account-lockout spec is described end to end.
- Not defeated by IP rotation, since the attacker's goal is a specific account.
- No false lockouts from shared networks.
Cons:
- Does not mitigate an attacker sweeping many accounts from one IP — that is a distinct problem (credential stuffing / distributed brute force), not the one this feature is scoped to solve.

### Option C — Hybrid per-account + per-IP
Pros:
- Covers both threat shapes.
Cons:
- Two storage keys, two decision paths, two sets of tests, for a v1 feature whose acceptance criteria only require the per-account behavior. Rejected under YAGNI — nothing in the current spec's acceptance criteria needs it.

## Consequences
### Positive
- Lockout decision logic in [ticket-b-lockout-decision-logic.md](tickets/ticket-b-lockout-decision-logic.md) has exactly one key to reason about.
- No risk of locking out unrelated users behind a shared IP.

### Negative / Trade-offs
- Distributed credential-stuffing across many accounts from a single source is not addressed by this feature. If that threat materializes, it needs its own spec (likely IP- or fingerprint-based throttling), not a retrofit of this counter.

## Reversal Cost
**Low.** The counter key is an internal implementation detail behind `AuthService`. Adding an IP dimension later is additive — it does not require renegotiating the per-account lockout contract this spec already commits to.

## Validation
Monitor false-lockout complaints (legitimate users locked out) after rollout. If distributed credential-stuffing attempts show up in abuse logs untouched by this feature, that is expected — it confirms the decision's scope was correctly limited, and is the trigger for a follow-up spec rather than evidence this ADR was wrong.
