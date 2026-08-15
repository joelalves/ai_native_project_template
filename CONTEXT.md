# Project Context and Ubiquitous Language

This file is the shared language between humans and agents.

## Domain Glossary

| Term | Canonical Meaning | Avoid |
|---|---|---|
| Entity | Define precisely | synonyms that create ambiguity |
| Workflow | A dependency graph of work units | using "workflow" to mean any checklist |
| Node | One bounded unit of work with defined input/output | multi-purpose mega-task |
| Edge | A real dependency where downstream consumes upstream output | sequencing without dependency |
| Checker Node | A quality gate validating upstream outputs before convergence | synthesis/rewrite node |
| Eval | A reproducible test of model/agent behaviour | subjective demo |

## Core Domain Rules
1. TBD.
2. TBD.

## System Boundaries
- In scope:
- Out of scope:

## Naming Conventions
Use the canonical terms in this file in:
- code;
- file names;
- tickets;
- specs;
- prompts;
- eval datasets.

## Open Questions
- [ ] TBD
