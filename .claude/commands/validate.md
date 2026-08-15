---
description: Validate repository structure and run the eval smoke check
allowed-tools: Bash(make validate:*), Bash(make eval-smoke:*)
---

Validate project structure:
!`make validate`

Smoke-check private eval datasets:
!`make eval-smoke`

Report both results plainly (pass/fail and any listed problems). Do not summarize a failure as a pass.
