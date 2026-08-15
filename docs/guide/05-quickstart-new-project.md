[← Back to guide index](README.md)

# 5. Quick Start — New Project

This is the recommended path when starting a project from zero.

## Step 1 — Copy the template

Copy the contents of this repository into the root of the new project. Two ways to do this:

**Automated** — from this template's root, run `scripts/create_project.py`:

```bash
python3 scripts/create_project.py ../my-project --name "My Project"
```

This copies the template (excluding `.git` and build/cache artifacts), fills the given name into `PROJECT.md`, runs `git init` + an initial commit, and validates the result. Flags:

```text
--name "<name>"   fill **Name:** in PROJECT.md (optional)
--no-example      skip copying docs/examples/
--no-git          skip git init / initial commit
```

Or via `make`:

```bash
make new-project TARGET=../my-project NAME="My Project"
```

**Manual** — copy the files yourself, then:

```bash
git init
git add .
git commit -m "chore: initialize AI-native engineering structure"
```

Expected starting point either way:

```text
my-project/
├── README.md
├── PROJECT.md
├── CONTEXT.md
├── AGENTS.md
├── AI_ARCHITECTURE.md
├── AI_PRINCIPLES.md
├── CLAUDE.md
├── SECURITY.md
├── .mcp.json.example
├── .claude/
├── ai/
├── docs/
├── evals/
├── tests/
├── wiki/
└── src/
```

If you're using Claude Code, `.claude/` already ships working slash commands (`/spec`, `/ticket`, `/adr`, `/feature`, `/bugfix`, `/impact-review`, `/validate`) and a `checker` subagent — see [23 · Using This Template with Claude Code](23-using-claude-code.md). Nothing further to configure for Step 4 below beyond that guide.

## Step 2 — Define the project

Complete:

```text
PROJECT.md
```

Define at least:

- product name;
- problem statement;
- primary users;
- desired outcomes;
- non-goals;
- constraints;
- security/privacy requirements;
- success metrics.

A good `PROJECT.md` should allow a new engineer or agent to answer:

> Why does this system exist?

## Step 3 — Define the shared language

Complete:

```text
CONTEXT.md
```

Add canonical domain terminology.

Example:

```text
Customer
Subscription
Entitlement
Invoice
Payment Attempt
Grace Period
```

Avoid having several names for the same business concept.

Bad:

```text
user
customer
client
account holder
```

when all four mean exactly the same thing.

Good:

```text
Customer = canonical domain term
```

Use that term consistently in code, specs, tickets, prompts, tests, evals and wiki pages.

## Step 4 — Configure the AI agent

The agent should treat:

```text
AGENTS.md
```

as the authoritative engineering operating manual.

For Claude-compatible workflows, `CLAUDE.md` provides project defaults that point back to `AGENTS.md`. Other coding agents should receive equivalent project-level instructions.

Do not duplicate the entire policy into every tool-specific file. Keep repository rules centralized.

## Step 5 — Configure `codebase-memory-mcp`

Role:

```text
LIVE STRUCTURAL CODE MEMORY
+
TOKEN-EFFICIENT CODE RETRIEVAL
```

The project-owned integration contract is under:

```text
ai/context-fabric/providers/codebase-memory-mcp/
```

Configure it to index only appropriate project directories.

Typical desired scope:

```text
src/**
tests/**
```

Typical exclusions:

```text
.git/**
node_modules/**
dist/**
build/**
.env*
secrets/**
tmp/**
```

The exact installation/configuration commands depend on the provider version being deployed. Follow upstream installation instructions, but preserve this repository's scope, freshness and security policies.

### Verify the integration

The agent should be able to answer structural questions such as:

```text
What calls AuthService.authenticate()?

Which modules depend on PaymentService?

Which routes reach UserRepository?

What is the likely blast radius of changing this interface?
```

The intended pattern is:

```text
structural query
      ↓
codebase-memory-mcp
      ↓
small relevant symbol/file set
      ↓
read exact source
```

not:

```text
read repository
 ↓
grep
 ↓
read
 ↓
grep
 ↓
read
 ↓
repeat
```

## Step 6 — Configure Graphify

Graphify has a different responsibility:

```text
CROSS-SOURCE PROJECT KNOWLEDGE GRAPH
```

Use it to connect source code, ADRs, specs, wiki pages, architecture documentation, schemas, infrastructure artifacts and project concepts.

Do not use Graphify as a redundant replacement for the live structural-code role assigned to `codebase-memory-mcp`.

Use Graphify when the question is closer to:

> What architecture and project knowledge is connected to this subsystem?

rather than:

> Who calls this exact method right now?

## Step 7 — Configure shell token efficiency

Configure RTK or an equivalent token-efficient shell layer where appropriate.

Use it for noisy outputs such as:

```text
tests
linters
git diff/status/log
package managers
builds
container logs
```

The filter must preserve:

- exit code;
- actionable errors;
- file/line references;
- enough context to debug failures.

Raw output remains the fallback whenever compressed output is insufficient.

## Step 8 — Validate the repository

Run:

```bash
make validate
make eval-smoke
```

or directly:

```bash
python3 scripts/validate_project.py
python3 scripts/eval_smoke.py
```

Before feature development begins, both should pass.

