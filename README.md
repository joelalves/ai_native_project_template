# AI-Native Engineering Project Template

A professional, stack-agnostic repository scaffold for building and maintaining software with AI coding agents.

This repository is not a prompt pack. It defines an **AI-Native Software Engineering Operating Model** covering requirements, context engineering, specs, architectural decisions, dependency-aware orchestration, structural code memory, token-efficient retrieval, TDD, reviews, evaluation, persistent project knowledge, and evidence-based release gates.

Introduces a formal **AI Context Fabric** and makes `codebase-memory-mcp` a first-class component for **Live Structural Code Memory + Token-Efficient Code Retrieval**. Graphify remains complementary as the **Cross-Source Project Knowledge Graph**, while RTK handles **Token-Efficient Shell / Tool Output**.

> `codebase-memory-mcp`, `Graphify` and `RTK` are placeholder names for these three roles, not specific packages this template installs or endorses. Swap them for whatever tools you actually deploy — see `ai/context-fabric/README.md#provider-names-are-placeholders`.

**Optimized for Claude Code.** `.claude/` ships working slash commands (`/spec`, `/ticket`, `/adr`, `/feature`, `/bugfix`, `/impact-review`, `/validate`), a `checker` subagent, and permission defaults that operationalize this model directly rather than leaving it as prose to follow. Other coding agents can still use this repository through `AGENTS.md`, which stays agent-agnostic by design. See [docs/guide/23-using-claude-code.md](docs/guide/23-using-claude-code.md).

---

# 1. What this repository is for

Use this template when you want AI agents to work on a software project without relying on:

- one enormous `CLAUDE.md`;
- repeated repository-wide scanning;
- chat history as project memory;
- undocumented architecture decisions;
- vague prompts such as “build feature X”;
- uncontrolled parallel agents;
- subjective “looks good” verification;
- public LLM benchmark scores alone.

The operating principle is:

> **Give the agent the smallest authoritative context required to make the next correct engineering decision.**

The repository separates five questions that are often mixed together:

```text
WHAT ARE WE BUILDING?
        ↓
PROJECT / SPEC

WHAT DOES THE DOMAIN MEAN?
        ↓
CONTEXT.md

WHY DID WE CHOOSE THIS?
        ↓
ADRs

WHAT EXISTS IN THE CODE?
        ↓
CODEBASE-MEMORY-MCP

WHAT MUST PASS?
        ↓
TESTS + EVALS + REVIEW GATES
```

---

# 2. Documentation

The rest of the operating model lives in [`docs/guide/`](docs/guide/README.md), split by topic — architecture, quick starts, day-to-day playbooks (building a feature, fixing a bug, using each context system) and reference material (Definition of Done, repository structure, adoption path).

Start here: **[docs/guide/README.md](docs/guide/README.md)** — the full index.

Want to see it applied instead of described? **[docs/examples/](docs/examples/README.md)** has a fully filled-out spec, ADR and tracer-bullet tickets for a sample feature.

Other root-level artifacts:

| File | Purpose |
|---|---|
| [`PROJECT.md`](PROJECT.md) | What is being built, for whom, and why |
| [`CONTEXT.md`](CONTEXT.md) | Canonical domain terminology |
| [`AGENTS.md`](AGENTS.md) | The authoritative, agent-agnostic operating manual |
| [`CLAUDE.md`](CLAUDE.md) | Claude Code defaults, pointing back to `AGENTS.md` |
| [`AI_PRINCIPLES.md`](AI_PRINCIPLES.md) | The 14 engineering principles behind this model |
| [`AI_ARCHITECTURE.md`](AI_ARCHITECTURE.md) | Memory/context layers and the retrieval hierarchy |
| [`SECURITY.md`](SECURITY.md) | Security checklist and AI/MCP-specific requirements |
| [`CONTRIBUTING.md`](CONTRIBUTING.md) | Change flow and impact-sensitive change requirements |
| [`CHANGELOG.md`](CHANGELOG.md) | Notable changes to the template itself |

---

# 3. Start a new project from this template

```bash
python3 scripts/create_project.py ../my-project --name "My Project"
```

Copies this template into `../my-project` (minus `.git` and build artifacts), fills the name into `PROJECT.md`, and runs `git init` + an initial commit. See [docs/guide/05-quickstart-new-project.md](docs/guide/05-quickstart-new-project.md), Step 1, for flags and the manual alternative.

---

# 4. Validate the repository

```bash
make validate
make eval-smoke
```

or directly:

```bash
python3 scripts/validate_project.py
python3 scripts/eval_smoke.py
```

Both should pass before feature development begins. See [docs/guide/05-quickstart-new-project.md](docs/guide/05-quickstart-new-project.md) for the full setup sequence.

---

# License

[MIT](LICENSE)
