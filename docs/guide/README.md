[← Back to project README](../../README.md)

# Guide Index

The full operating model, split by topic. Read top to bottom for the complete picture, or jump straight to what you need.

Want a worked example instead of prose? See **[docs/examples/](../examples/README.md)** — a fully filled-out spec, ADR and tracer-bullet tickets for a sample feature.

## Model

| Guide | Covers |
|---|---|
| [02 · Architecture](02-architecture.md) | The end-to-end flow from requirement to release, and how the AI Context Fabric fits in |
| [03 · The seven engineering layers](03-engineering-layers.md) | Requirements, planning, orchestration, context fabric, implementation, token efficiency, evaluation |
| [04 · Context systems and ownership](04-context-ownership.md) | Which artifact is authoritative for which question, and the retrieval-routing rule |

## Getting started

| Guide | Covers |
|---|---|
| [05 · Quick Start — New Project](05-quickstart-new-project.md) | Bootstrapping the template into a brand-new project |
| [06 · Quick Start — Existing / Brownfield Project](06-quickstart-brownfield.md) | Adopting the template into a codebase that already exists |

## Day-to-day playbooks

| Guide | Covers |
|---|---|
| [07 · How to Build a Feature](07-building-a-feature.md) | The default feature lifecycle, step by step |
| [08 · How to Fix a Bug](08-fixing-a-bug.md) | Reproduce → minimise → hypotheses → root-cause fix → regression test |
| [09 · How to Use `codebase-memory-mcp`](09-codebase-memory-mcp.md) | Structural code retrieval — when to use it, when not to |
| [10 · How to Use Graphify](10-graphify.md) | Cross-source project knowledge graph — role and boundaries |
| [11 · How to Use the LLM Wiki](11-llm-wiki.md) | What durable knowledge belongs in the wiki, and what doesn't |
| [12 · How to Use Evals](12-evals.md) | Public benchmarks vs. private evals vs. context-efficiency experiments |
| [13 · Daily Engineering Workflow](13-daily-workflow.md) | The routine, 14-step mental model for ordinary work |
| [14 · Recommended Agent Session Bootstrap](14-session-bootstrap.md) | What context to load at the start of a session, in what order |
| [15 · Freshness Model](15-freshness-model.md) | When derived indexes must be refreshed before you trust them |

## Reference

| Guide | Covers |
|---|---|
| [16 · Definition of Done](16-definition-of-done.md) | The checklist a non-trivial change must clear |
| [17 · Repository Structure](17-repository-structure.md) | The full directory tree, annotated |
| [18 · Artifact Ownership](18-artifact-ownership.md) | One-line lookup table: "where does X live?" |
| [19 · What Not to Do](19-what-not-to-do.md) | The failure mode this template is trying to avoid — process for its own sake |
| [20 · Minimal Adoption Path](20-adoption-path.md) | Five levels of adoption, from foundation to full measurement |
| [21 · Recommended First Real Exercise](21-first-exercise.md) | A contained first exercise to run the whole loop once before betting a real feature on it |
| [22 · Golden Path Summary](22-golden-path-summary.md) | The entire model as one diagram |
| [23 · Using This Template with Claude Code](23-using-claude-code.md) | The `.claude/` slash commands, checker subagent, settings and MCP wiring that operationalize this model in Claude Code |
