# AI-Native Engineering Project Template

A professional, stack-agnostic repository scaffold for building and maintaining software with AI coding agents.

This repository is not a prompt pack. It defines an **AI-Native Software Engineering Operating Model** covering requirements, context engineering, specs, architectural decisions, dependency-aware orchestration, structural code memory, token-efficient retrieval, TDD, reviews, evaluation, persistent project knowledge, and evidence-based release gates.

Introduces a formal **AI Context Fabric** and makes `codebase-memory-mcp` a first-class component for **Live Structural Code Memory + Token-Efficient Code Retrieval**. Graphify remains complementary as the **Cross-Source Project Knowledge Graph**, while RTK handles **Token-Efficient Shell / Tool Output**.

> `codebase-memory-mcp`, `Graphify` and `RTK` are placeholder names for these three roles, not specific packages this template installs or endorses. Swap them for whatever tools you actually deploy — see `ai/context-fabric/README.md#provider-names-are-placeholders`.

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

# 2. Architecture

```text
                           HUMAN / TEAM
                                │
                                ▼
                        REQUIREMENT / IDEA
                                │
                                ▼
                        ALIGNMENT LAYER
                         grill-with-docs
                                │
                   ┌────────────┴────────────┐
                   ▼                         ▼
              CONTEXT.md                    ADRs
                   │                         │
                   └────────────┬────────────┘
                                ▼
                              SPEC
                                │
                                ▼
                             TICKETS
                                │
                                ▼
                     WORKFLOW DEPENDENCY DAG
                                │
                    ┌───────────┼───────────┐
                    ▼           ▼           ▼
                 NODE A      NODE B      NODE C
                    │           │           │
                 YAGNI        YAGNI       YAGNI
                    │           │           │
                   TDD         TDD         TDD
                    └───────────┼───────────┘
                                ▼
                           CHECKER NODE
                                │
                                ▼
                           INTEGRATION
                                │
              ┌─────────────────┼─────────────────┐
              ▼                 ▼                 ▼
        SECURITY REVIEW   STANDARDS REVIEW    SPEC REVIEW
              └─────────────────┼─────────────────┘
                                ▼
                              EVALS
                                │
                                ▼
                           FINAL GATE
                                │
                                ▼
                             RELEASE
```

The agent retrieves context through the **AI Context Fabric**:

```text
                    AI CONTEXT FABRIC
                            │
          ┌─────────────────┼──────────────────┐
          ▼                 ▼                  ▼
 CODEBASE-MEMORY-MCP     GRAPHIFY           LLM WIKI
 Structural Memory      Project KG        Learned Memory
 Token-Efficient        Cross-source      Durable knowledge
 Code Retrieval         semantics
          │                 │                  │
          └─────────────────┼──────────────────┘
                            ▼
                         AI AGENT
                            │
                     ┌──────┴──────┐
                     ▼             ▼
                 SOURCE CODE      RTK
                                Shell token
                                 efficiency
```

---

# 3. The seven engineering layers

## 3.1 Requirements & Alignment

Artifacts:

```text
PROJECT.md
CONTEXT.md
docs/adr/
```

Purpose:

- define the product and constraints;
- establish shared domain language;
- resolve ambiguity before implementation;
- persist expensive or hard-to-reverse decisions.

Recommended flow:

```text
idea
 ↓
grill-with-docs / structured discovery
 ↓
shared language
 ↓
architectural decisions
 ↓
spec-ready understanding
```

## 3.2 Planning

Artifacts:

```text
docs/specs/
docs/tickets/
```

A non-trivial feature should become:

```text
SPEC
 │
 ├── behavior
 ├── scope
 ├── non-goals
 ├── security/privacy
 ├── acceptance criteria
 ├── test strategy
 └── eval strategy
       ↓
TRACER-BULLET TICKETS
```

Tickets are bounded work units, not mini-projects. An edge between tickets exists only when one ticket **actually consumes the output** of another.

## 3.3 Orchestration

Artifacts:

```text
ai/orchestration/
ai/orchestration/workflows/
```

The project models execution as a dependency graph:

```text
Ticket A ─┐
          ├── Checker ── Integration
Ticket B ─┤
          │
Ticket C ─┘
```

Independent nodes may execute in parallel. Use a **checker node** before outputs converge. Default to static, auditable DAGs. Use dynamic orchestration only when runtime discoveries genuinely determine what must happen next.

## 3.4 AI Context Fabric

Artifacts:

```text
ai/context-fabric/
├── RETRIEVAL_POLICY.md
├── FRESHNESS_POLICY.md
├── routing/
└── providers/
```

The Context Fabric determines:

- where the agent should retrieve information;
- which source is authoritative;
- whether an index must be refreshed;
- how much context should be loaded;
- when source verification is required.

The goal is **not maximum context**. The goal is:

```text
minimum sufficient
+
authoritative
+
fresh
+
task-relevant
context
```

## 3.5 Implementation & Verification

Core disciplines:

- YAGNI;
- minimal coherent diff;
- TDD where practical;
- systematic debugging;
- source verification;
- spec review;
- standards review;
- security review;
- checker gates.

## 3.6 Context & Token Efficiency

Two complementary mechanisms:

```text
CODEBASE-MEMORY-MCP
        ↓
reduces unnecessary
repository exploration
```

and:

```text
RTK
 ↓
reduces unnecessary
terminal/tool output
```

Correctness always outranks token savings.

## 3.7 Evaluation & Learning

Artifacts:

```text
evals/
tests/
wiki/
```

Tests answer:

> Does the software behave correctly?

Private evals answer:

> Does the model/agent behave correctly for this project?

Public benchmarks answer:

> How capable is this model in more general benchmark tasks?

Do not confuse these three questions.

---

# 4. Context systems and ownership

| System | Primary question | Authority |
|---|---|---|
| Source code | What is the exact implementation now? | repository |
| `codebase-memory-mcp` | What exists and how is current code structurally connected? | indexed structural graph |
| Graphify | How are code, docs, architecture and concepts related? | project knowledge graph |
| `CONTEXT.md` | What do canonical domain terms mean? | shared language |
| ADRs | Why was this durable decision made? | decision record |
| Specs | What behavior/change are we building? | approved specification |
| Tickets | What bounded work is active? | work item |
| LLM Wiki | What durable project knowledge have we learned? | curated knowledge |
| RTK | How do we suppress irrelevant terminal output? | filtered execution |

## Retrieval rule

**Do not ask every context system the same question.** Route by intent:

```text
Exact current implementation?
→ source file

Exact string?
→ grep / repository search

Who calls this?
What depends on this?
What is the blast radius?
→ codebase-memory-mcp

How is this subsystem related to docs/ADRs/specs?
→ Graphify

What does this domain term mean?
→ CONTEXT.md

Why did we choose this?
→ ADR

What should this feature do?
→ Spec

What should I implement now?
→ Ticket

What have we learned over time?
→ LLM Wiki
```

---

# 5. Quick Start — New Project

This is the recommended path when starting a project from zero.

## Step 1 — Copy the template

Copy the contents of this repository into the root of the new project.

Expected starting point:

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
├── ai/
├── docs/
├── evals/
├── tests/
├── wiki/
└── src/
```

Initialize version control if required:

```bash
git init
git add .
git commit -m "chore: initialize AI-native engineering structure"
```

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

---

# 6. Quick Start — Existing / Brownfield Project

Do not immediately dump the entire existing repository into the agent context.

Use this sequence.

## Phase 1 — Establish project identity

Create or complete:

```text
PROJECT.md
CONTEXT.md
```

Capture what is already true. Do not redesign the product while documenting it.

## Phase 2 — Index the existing codebase

Configure `codebase-memory-mcp` and build the structural view before asking the agent to explain the architecture.

Use structural queries to discover:

- main entry points;
- important modules;
- interfaces;
- high fan-in/fan-out components;
- route/service paths;
- persistence boundaries;
- shared libraries;
- test locations.

Then verify important findings against source.

## Phase 3 — Document architecture incrementally

Start with:

```text
wiki/architecture/system.md
```

Document:

- main components;
- trust boundaries;
- critical data flows;
- external systems;
- major failure modes.

Create ADRs only for decisions that are known or newly made. Do not fabricate historical rationale.

If the reason for an old choice is unknown, record it as unknown rather than inventing it.

## Phase 4 — Build the project knowledge graph

Once core project documents exist, configure Graphify to connect:

```text
code
+
architecture docs
+
ADRs
+
specs
+
wiki
```

The structural index tells the agent **what exists**. The project graph helps explain **how heterogeneous project knowledge relates**.

## Phase 5 — Baseline tests and evals

Before large AI-driven changes, establish a baseline:

```text
existing tests
+
security checks
+
private evals
+
selected public benchmark baseline
```

This lets you distinguish “the agent changed something” from “the system actually improved.”

---

# 7. How to Build a Feature

This is the default feature lifecycle.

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

---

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

---

# 9. How to Use `codebase-memory-mcp`

## Use it first for structural questions

Examples:

```text
Who calls this function?
What implements this interface?
What depends on this module?
Which HTTP route reaches this service?
What is affected by this git diff?
What are the structural neighbors of this symbol?
```

## Do not use it instead of source code

Bad workflow:

```text
graph answer
   ↓
assume implementation
   ↓
edit
```

Correct workflow:

```text
graph answer
   ↓
identify seam
   ↓
read source
   ↓
edit
```

## Use it to reduce tokens

Without structural memory:

```text
search
 ↓
read
 ↓
follow import
 ↓
read
 ↓
search callers
 ↓
read
 ↓
repeat
```

With structural memory:

```text
structural query
 ↓
relevant symbols
 ↓
targeted reads
```

Measure the improvement in input tokens, tool calls, file reads, latency and correctness. Token savings are useful only if correctness does not regress.

---

# 10. How to Use Graphify

Use Graphify for **project-level semantic relationships**.

Typical questions:

```text
Which ADRs relate to authentication?
Which specs and architecture docs mention this subsystem?
How do payment code, infrastructure, schemas and design docs connect?
Which project concepts form a subsystem/community?
```

Do not fan out the same structural code question to both Graphify and `codebase-memory-mcp` by default.

The division is:

```text
codebase-memory-mcp
→ LIVE STRUCTURAL CODE MEMORY

Graphify
→ CROSS-SOURCE PROJECT KNOWLEDGE GRAPH
```

---

# 11. How to Use the LLM Wiki

The wiki is not a dump of agent conversations.

Store only durable validated knowledge.

Good wiki content:

```text
How authentication works
How deployments are performed
Recurring production failure patterns
Subsystem ownership
Integration behavior
Operational lessons learned
```

Do not put here raw code, temporary hypotheses, secrets, unresolved speculation or architectural decisions that belong in ADRs.

Useful routing rule:

```text
CHAT
 ↓
Is this durable and validated?
 ├─ No → discard
 └─ Yes
      ↓
Where does it belong?
      ├─ terminology → CONTEXT.md
      ├─ decision → ADR
      ├─ desired behavior → Spec
      ├─ current work → Ticket
      └─ learned knowledge → Wiki
```

---

# 12. How to Use Evals

The repository starts with:

```text
evals/
├── benchmark-suite.yaml
├── private/
│   ├── core.jsonl
│   ├── security.jsonl
│   └── context-fabric.jsonl
├── rubrics/
└── results/
```

## Public benchmarks

Use them for broad model comparison. Candidate categories in the starter configuration include:

```text
MMLU / MMLU-Pro
HellaSwag
WinoGrande
ARC
GPQA
GSM8K
TruthfulQA
```

Treat task identifiers as adapter configuration: map them to the exact evaluation harness/version you deploy.

## Private evals

These matter more for project approval.

Examples:

```text
Does the agent follow our output contract?
Does it fabricate missing source information?
Does it route structural questions to the correct tool?
Does it detect a stale code graph before blast-radius analysis?
Does it handle secrets safely?
```

## Context-efficiency experiment

A useful experiment is:

```text
A. agent + normal grep/read
B. agent + codebase-memory-mcp
C. agent + codebase-memory-mcp + RTK
```

Measure:

```text
correctness
critical failures
input tokens
tool calls
irrelevant file reads
latency
```

Do not optimize solely for tokens.

---

# 13. Daily Engineering Workflow

For routine work, the mental model is:

```text
1. Understand requirement
2. Resolve ambiguity
3. Read spec/ticket
4. Route context
5. Query structural memory
6. Read exact source
7. Implement smallest change
8. Test
9. Refresh structural graph
10. Analyze impact
11. Review
12. Eval
13. Sync docs/wiki
14. Commit
```

The agent should not restart repository discovery from zero every session.

---

# 14. Recommended Agent Session Bootstrap

A new engineering session should begin with targeted context.

Recommended order:

```text
PROJECT.md
  ↓
CONTEXT.md
  ↓
AI_PRINCIPLES.md
  ↓
AGENTS.md
  ↓
current spec
  ↓
current ticket
  ↓
relevant ADRs
  ↓
structural retrieval
  ↓
exact source
```

Avoid automatically loading all ADRs, all wiki pages, all source files, all specs and all historical tickets unless the task requires them.

---

# 15. Freshness Model

Derived graphs are accelerators, not authority.

## Source code

Always authoritative for current implementation.

## `codebase-memory-mcp`

Expected to operate as live/incremental structural memory.

Check freshness after:

```text
branch switch
large rebase
bulk refactor
major code generation
graph/source conflict
```

Require a fresh index before important blast-radius analysis, security impact review, release impact review and architecture-changing review.

## Graphify

Can operate on a slower lifecycle.

Typical refresh triggers:

```text
architecture-changing PR
important ADR/spec update
milestone
release
significant documentation update
```

---

# 16. Definition of Done

A non-trivial change is done only when:

- acceptance criteria pass;
- relevant tests pass;
- applicable private evals pass;
- structural impact was considered;
- structural index freshness was verified where required;
- security findings are resolved or explicitly accepted;
- standards review passes;
- spec review passes;
- checker has no unresolved critical output;
- documentation is synchronized;
- no unjustified abstraction/dependency was introduced;
- compressed tool output did not hide unresolved evidence.

---

# 17. Repository Structure

```text
.
├── README.md
├── PROJECT.md
├── CONTEXT.md
├── AGENTS.md
├── CLAUDE.md
├── AI_ARCHITECTURE.md
├── AI_PRINCIPLES.md
├── SECURITY.md
├── CONTRIBUTING.md
├── CHANGELOG.md
│
├── ai/
│   ├── context-fabric/
│   │   ├── README.md
│   │   ├── RETRIEVAL_POLICY.md
│   │   ├── FRESHNESS_POLICY.md
│   │   ├── routing/
│   │   │   └── context-router.yaml
│   │   └── providers/
│   │       ├── codebase-memory-mcp/
│   │       └── graphify/
│   │
│   ├── orchestration/
│   │   ├── CHECKER_POLICY.md
│   │   └── workflows/
│   │       ├── feature-delivery.yaml
│   │       ├── code-impact-review.yaml
│   │       ├── bug-fix.yaml
│   │       └── research-diamond.yaml
│   │
│   ├── integrations/
│   │   ├── codebase-memory-mcp/
│   │   ├── graphify/
│   │   ├── ponytail/
│   │   ├── rtk/
│   │   └── skills/
│   │
│   └── prompts/
│
├── docs/
│   ├── adr/
│   ├── specs/
│   ├── tickets/
│   └── runbooks/
│
├── evals/
│   ├── private/
│   ├── rubrics/
│   └── results/
│
├── wiki/
│   ├── architecture/
│   └── operations/
│
├── src/
├── tests/
└── scripts/
```

---

# 18. Artifact Ownership

Use this table whenever you are unsure where information should live.

| Information | Artifact |
|---|---|
| Why the product exists | `PROJECT.md` |
| Canonical terminology | `CONTEXT.md` |
| AI engineering rules | `AGENTS.md` / `AI_PRINCIPLES.md` |
| Architecture rationale | ADR |
| Desired feature behavior | Spec |
| Bounded work | Ticket |
| Work dependencies | Workflow DAG |
| Current structural code relationships | `codebase-memory-mcp` |
| Cross-source project relationships | Graphify |
| Exact implementation | Source |
| Software behavior verification | Tests |
| Agent/model behavior verification | Private evals |
| Durable learned knowledge | Wiki |
| Noisy shell output reduction | RTK |

---

# 19. What Not to Do

Do not turn the repository into a documentation bureaucracy.

Avoid:

```text
ADR for every tiny code choice
Spec for typo fixes
Graph query for an exact string
Wiki page for temporary debugging notes
New abstraction because an AI agent suggested one
Dynamic DAG where a static one works
Running every benchmark on every commit
Loading every context source into every prompt
```

The architecture exists to reduce ambiguity and waste, not create process for its own sake.

---

# 20. Minimal Adoption Path

You do not need every integration on day one.

## Level 1 — Foundation

Use:

```text
PROJECT.md
CONTEXT.md
AGENTS.md
ADRs
Specs
Tickets
Tests
```

## Level 2 — AI Context Engineering

Add:

```text
codebase-memory-mcp
RETRIEVAL_POLICY
FRESHNESS_POLICY
```

## Level 3 — Engineering Orchestration

Add:

```text
dependency DAGs
parallel agents
checker nodes
TDD
structured reviews
```

## Level 4 — Knowledge & Efficiency

Add:

```text
Graphify
LLM Wiki
RTK
```

## Level 5 — Measurement

Add:

```text
private evals
public benchmark baseline
token/tool-call measurement
agent/model comparisons
```

The architecture should grow with the project.

---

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

---

# 22. Golden Path Summary

```text
IDEA
  ↓
ALIGN
  ↓
DOCUMENT DOMAIN + DECISIONS
  ↓
SPECIFY
  ↓
DECOMPOSE
  ↓
MAP REAL DEPENDENCIES
  ↓
ROUTE CONTEXT
  ↓
QUERY STRUCTURAL MEMORY
  ↓
VERIFY SOURCE
  ↓
IMPLEMENT MINIMALLY
  ↓
TEST
  ↓
REFRESH STRUCTURAL MEMORY
  ↓
ANALYZE BLAST RADIUS
  ↓
SECURITY + STANDARDS + SPEC REVIEW
  ↓
CHECKER
  ↓
PRIVATE EVALS
  ↓
SYNC KNOWLEDGE
  ↓
FINAL GATE
  ↓
RELEASE
```

That is the intended operating model of this repository.

The project is **AI-native**, but the engineering principle remains conventional:

> **AI accelerates the work. Evidence determines whether the work is correct.**
