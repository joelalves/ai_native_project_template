# Agent Skills Integration
Recommended engineering flow:

```text
grill-with-docs → to-spec → to-tickets → implement
                                      ↳ tdd
                                      ↳ diagnosing-bugs
                                  → code-review
```

Supporting skills may include domain-modeling, codebase-design, research, resolving-merge-conflicts, improve-codebase-architecture, handoff and grill-me for non-code decisions.

Repository policy remains authoritative over third-party skill defaults.

For Claude Code specifically, this repository also ships its own `.claude/commands/` slash commands and a `checker` subagent that operationalize the workflows above directly — see `docs/guide/23-using-claude-code.md`.
