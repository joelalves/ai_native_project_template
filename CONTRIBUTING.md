# Contributing

## Change flow
1. Reference/create a spec for non-trivial work.
2. Use tracer-bullet tickets with real dependencies only.
3. Use Context Fabric routing to locate relevant code/context.
4. Verify structural graph findings against exact source before editing.
5. Keep the diff minimal.
6. Add tests and private evals where applicable.
7. Refresh structural/project indexes when required.
8. Update docs/context.
9. Complete standards + spec + security review before merge.

## Impact-sensitive changes
For public interfaces, authorization, shared libraries, core domain types, persistence boundaries or cross-service contracts: require a fresh structural index, run `code-impact-review`, and verify affected tests/evals.

Each commit should be explainable, reviewable and reversible where practical.
