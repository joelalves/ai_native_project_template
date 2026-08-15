# ADR-0002: Adopt an AI Context Fabric with Live Structural Code Memory

- **Status:** Accepted
- **Date:** YYYY-MM-DD
- **Owners:** Engineering

## Context
Coding agents repeatedly consume tokens and tool calls rediscovering repository structure. A single undifferentiated memory system also creates ambiguity about authority, freshness and intended use.

## Decision
Adopt explicit memory roles:
- `codebase-memory-mcp` — **Live Structural Code Memory + Token-Efficient Code Retrieval**
- Graphify — **Cross-Source Project Knowledge Graph**
- `CONTEXT.md` — **Domain Memory / Ubiquitous Language**
- ADRs — **Decision Memory**
- Specs/Tickets — **Desired Behavior / Active Work Memory**
- LLM Wiki — **Learned / Operational Memory**
- RTK — **Token-Efficient Shell/Tool Output**

Agents route queries to the appropriate system instead of querying all systems.

## Authority
Source code is authoritative for current implementation; approved specs for desired behavior; ADRs for recorded rationale; derived indexes must be refreshed when stale.

## Consequences
### Positive
Fewer broad scans and grep/read cycles, lower context consumption for structural questions, clearer authority, better impact analysis and less duplicated retrieval.

### Trade-offs
Freshness must be managed; MCP/tool security requires policy; routing discipline is required; token savings must be measured against correctness.

## Validation
Track input tokens, file reads, tool calls, structural-query accuracy, stale-index incidents and critical eval regressions.
