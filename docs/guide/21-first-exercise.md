[← Back to guide index](README.md)

# 21. Recommended First Real Exercise

Before using the template on a critical feature, choose one contained change.

Example:

```text
Add rate limiting to one API endpoint.
```

Run the complete loop:

```text
Requirement
   ↓
grilling
   ↓
Spec
   ↓
Ticket(s)
   ↓
structural retrieval
   ↓
source verification
   ↓
TDD
   ↓
implementation
   ↓
freshness / impact analysis
   ↓
reviews
   ↓
private evals
   ↓
wiki / ADR update if needed
   ↓
commit
```

Measure:

```text
tokens
tool calls
time
bugs found
review findings
rework
```

Then compare it with your previous AI-assisted development workflow.

See [docs/examples/account-lockout/](../examples/account-lockout/README.md) for what a completed spec, ADR and set of dependency-aware tickets look like filled out, if you want a concrete reference before running this exercise on your own feature.

