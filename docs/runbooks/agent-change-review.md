# Runbook: Reviewing an AI-Generated Change
1. Identify originating spec and ticket.
2. Confirm structural index freshness if used.
3. Inspect actual diff, not the agent summary.
4. Run/inspect structural blast-radius analysis for impact-sensitive changes.
5. Verify critical graph paths against source.
6. Check whether abstractions/dependencies are necessary.
7. Review security boundaries.
8. Run relevant tests and private evals.
9. Compare behaviour against acceptance criteria.
10. Confirm documentation/context/index updates.
11. Record unresolved risks.
12. Approve only with concrete evidence.
