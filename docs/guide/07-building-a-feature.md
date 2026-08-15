[← Back to guide index](README.md)

# 7. How to Build a Feature

This is the default feature lifecycle.

The example threaded through the steps below (account lockout) is filled out as real artifacts, not just prose, in [docs/examples/account-lockout/](../examples/account-lockout/README.md) — a completed spec, ADR and four dependency-aware tickets you can use as a reference shape.

## Step 1 — Start from the requirement

Example:

```text
Add account lockout after repeated failed login attempts.
```

Do **not** immediately ask the agent to implement it.

## Step 2 — Alignment / grilling

Resolve questions such as:

```text
How many failures trigger lockout?
Is the counter per account or IP?
How long does lockout last?
Can administrators unlock accounts?
Does a successful login reset the counter?
What audit event must be generated?
What happens in distributed deployments?
```

Persist results into the correct artifacts:

```text
domain terminology → CONTEXT.md
durable architecture decision → ADR
feature behavior → Spec
```

## Step 3 — Create the spec

Copy:

```text
docs/specs/TEMPLATE.md
```

to something such as:

```text
docs/specs/account-lockout.md
```

Complete problem, scope, non-goals, desired behavior, domain impact, interfaces/seams, security/privacy, acceptance criteria, test strategy, eval strategy and rollout/rollback.

Example acceptance criteria:

```text
- Account locks after five failed authentication attempts.
- Lockout lasts fifteen minutes.
- Successful authentication resets the failure counter.
- Lockout events are auditable.
- Existing authentication behavior does not regress.
```

## Step 4 — Structural discovery

Before writing the implementation plan, query `codebase-memory-mcp`.

Example questions:

```text
What handles login requests?

Which function ultimately validates credentials?

Who calls AuthService.authenticate()?

Where are authentication failures recorded?

Which tests currently cover failed login?
```

The output should identify the relevant code surface. Then open the exact source files.

```text
STRUCTURAL GRAPH
       ↓
find relevant seam
       ↓
SOURCE VERIFICATION
```

## Step 5 — Query project knowledge if needed

If the feature affects architecture or existing design decisions, use Graphify to locate relevant ADRs, architecture documentation, security docs, related specs, wiki pages or infrastructure artifacts.

This step is optional. Do not query Graphify merely because it exists.

## Step 6 — Decompose into tracer-bullet tickets

Example:

```text
Ticket A
Add failed-login persistence behavior.

Ticket B
Add lockout decision logic.

Ticket C
Expose audit event.

Ticket D
Add API behavior and user-facing error handling.
```

Now test dependencies. Ask for every arrow:

> Does B actually consume the output of A?

Possible graph:

```text
A
│
▼
B ─────┐
       ├── D
C ─────┘
```

If C does not depend on B, do not serialize them.

## Step 7 — Create/update the workflow DAG

Represent the execution under:

```text
ai/orchestration/workflows/
```

Use `feature-delivery.yaml` as the default model. Independent work can run in parallel. Parallel work must converge through an explicit quality gate.

## Step 8 — Implement with TDD and YAGNI

For each node:

```text
expected behavior
      ↓
failing test
      ↓
smallest implementation
      ↓
green
      ↓
refactor only if justified
```

Before adding code, ask:

```text
Can this be solved with no new code?
Does the platform already support it?
Can the standard library solve it?
Can an existing dependency solve it?
Can a small local implementation solve it?
```

New abstractions are the last option, not the first.

## Step 9 — Refresh structural memory

After meaningful code changes:

```text
implementation
      ↓
freshness check
      ↓
refresh/reindex if required
```

See:

```text
ai/context-fabric/FRESHNESS_POLICY.md
```

## Step 10 — Run blast-radius analysis

Use:

```text
ai/orchestration/workflows/code-impact-review.yaml
```

Conceptually:

```text
git diff
   ↓
changed symbols
   ↓
codebase-memory-mcp
   ↓
callers / dependents / routes / interfaces
   ↓
source verification
   ↓
test/eval coverage map
```

This is especially important for authentication, authorization, shared libraries, public interfaces, persistence models, core domain types and cross-service contracts.

## Step 11 — Run reviews in parallel

Where independent:

```text
             CODE CHANGE
                  │
       ┌──────────┼──────────┐
       ▼          ▼          ▼
   SECURITY    STANDARDS    SPEC
    REVIEW      REVIEW      REVIEW
       └──────────┼──────────┘
                  ▼
               CHECKER
```

Each review answers a different question.

### Security review

> Did the change create unacceptable security/privacy risk?

### Standards review

> Does the implementation preserve repository engineering standards?

### Spec review

> Does the implementation actually satisfy the agreed behavior?

Do not merge these into one vague “review the code” prompt.

## Step 12 — Run the checker

The checker is a gate, not a writer.

Allowed outcomes:

```text
PASS
RETRY
DROP
BLOCK
```

It checks missing output, malformed output, contradictions, unverified claims, failed acceptance criteria and security blockers.

Only checker-approved outputs may converge.

## Step 13 — Run tests and evals

Run software tests relevant to the change:

```text
unit
integration
end-to-end
regression
security
```

Then run relevant private agent/LLM evals:

```text
instruction following
structured output
hallucination resistance
security behavior
retrieval routing
freshness handling
tool-use correctness
```

Do not run every possible eval for every tiny change. Select suites based on risk and affected behavior.

## Step 14 — Synchronize knowledge

After a successful change:

```text
Terminology changed?
→ CONTEXT.md

Durable architectural decision changed?
→ docs/adr/

Desired behavior changed?
→ docs/specs/

Durable operational knowledge learned?
→ wiki/

AI failure mode discovered that must never recur?
→ evals/private/

Cross-source relationships materially changed?
→ refresh Graphify according to policy
```

## Step 15 — Final gate

A feature is complete only when the Definition of Done in `AGENTS.md` passes.

```text
ACCEPTANCE CRITERIA
       +
TESTS
       +
PRIVATE EVALS
       +
IMPACT REVIEW
       +
SECURITY
       +
SPEC REVIEW
       +
STANDARDS REVIEW
       +
DOC SYNC
       =
RELEASE CANDIDATE
```

