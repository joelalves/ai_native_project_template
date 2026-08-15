[← Back to guide index](README.md)

# 8. How to Fix a Bug

Use:

```text
ai/orchestration/workflows/bug-fix.yaml
```

The intended loop is:

```text
REPRODUCE
   ↓
MINIMISE
   ↓
HYPOTHESES
   ↓
INSTRUMENT
   ↓
ROOT-CAUSE FIX
   ↓
REGRESSION TEST
   ↓
IMPACT REVIEW
   ↓
CODE REVIEW
```

Avoid:

```text
bug
 ↓
guess
 ↓
random code change
 ↓
"should be fixed"
```

A material bug should normally leave behind either a regression test or a private eval, depending on whether the failure belongs to software behavior or agent/model behavior.

