[← Back to guide index](README.md)

# 23. Using This Template with Claude Code

This repository ships working Claude Code tooling under `.claude/` that operationalizes the workflows described elsewhere in this guide, so the model is something Claude Code actually runs, not just prose it might follow.

## How the pieces fit together

```text
CLAUDE.md
  → points to AGENTS.md as the authoritative operating manual
      (per docs/guide/05-quickstart-new-project.md, Step 4:
       do not duplicate policy into every tool-specific file)

.claude/commands/*.md
  → slash commands that operationalize specific guide sections

.claude/agents/checker.md
  → a real subagent implementing the Checker Node
    (ai/orchestration/CHECKER_POLICY.md)

.claude/settings.json
  → allow-lists this repo's own validation commands

.mcp.json.example
  → placeholder wiring for a structural-memory MCP server
```

`CLAUDE.md` stays a thin pointer to `AGENTS.md` deliberately — see the repository's own rule against duplicating policy into every tool-specific file. Everything Claude-Code-specific (commands, subagents, settings) lives here instead, where it can change without touching the agent-agnostic operating manual.

## Slash commands

| Command | Operationalizes |
|---|---|
| `/spec <name>` | [07 · How to Build a Feature](07-building-a-feature.md), Steps 1–3 — alignment, then a filled `docs/specs/<name>.md` |
| `/ticket <name>` | [07 · How to Build a Feature](07-building-a-feature.md), Step 6 — a bounded ticket with real dependencies only |
| `/adr <title>` | A new `docs/adr/NNNN-*.md`, numbered correctly, only for durable/hard-to-reverse decisions |
| `/feature <description>` | The full feature lifecycle, `ai/orchestration/workflows/feature-delivery.yaml`, end to end |
| `/bugfix <description>` | The bug-fix loop, `ai/orchestration/workflows/bug-fix.yaml` |
| `/impact-review` | Blast-radius review against the current diff, `ai/orchestration/workflows/code-impact-review.yaml` |
| `/validate` | `make validate` + `make eval-smoke`, reported plainly |

Each command references the exact files it's operationalizing rather than re-describing the process, so updates to the guide or the workflow YAMLs stay the single source of truth — the commands just point at them.

## The `checker` subagent

`.claude/agents/checker.md` turns the [Checker Node concept](../../ai/orchestration/CHECKER_POLICY.md) into something Claude Code can actually invoke: a subagent with no tools beyond read/search/bash, whose only job is to classify upstream work as `PASS` / `RETRY` / `DROP` / `BLOCK`. Use it before any convergence point — the same rule as [03 · The seven engineering layers](03-engineering-layers.md), §3.3 Orchestration: independent nodes may run in parallel, but a checker gates the merge.

## Structural memory and MCP

`ai/context-fabric/providers/codebase-memory-mcp/` documents the **role** — live structural code memory — not a specific installable server (see [`ai/context-fabric/README.md#provider-names-are-placeholders`](../../ai/context-fabric/README.md)). `.mcp.json.example` at the repo root is the wiring point: copy it to `.mcp.json` and fill in the `command`/`args` for whatever MCP server you actually deploy for that role, then Claude Code will offer it as a tool.

**You do not need an MCP server to start.** Claude Code's built-in Read, Grep and Glob already satisfy "exact implementation" and "exact string" retrieval (the top two rows of [04 · Context systems and ownership](04-context-ownership.md)). A dedicated structural-memory provider mainly pays off for the callers/dependents/blast-radius questions in [09 · How to Use `codebase-memory-mcp`](09-codebase-memory-mcp.md) — add it when those questions get expensive to answer by grep alone, not before.

## Permissions

`.claude/settings.json` allow-lists only this repository's own validation commands (`make validate`, `make eval-smoke`) and read-only git inspection (`git status`, `git diff`, `git log`). It intentionally does not pre-approve anything that writes, deletes or pushes — those still prompt, same as any other repository.
