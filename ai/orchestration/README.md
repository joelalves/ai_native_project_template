# Orchestration Model
A workflow is a directed acyclic graph unless explicitly declared dynamic.

Every node should define `id`, purpose, inputs, outputs, dependencies, acceptance and failure policy.

Create an edge only when downstream consumes upstream output. When independent branches converge, validate them through a checker gate. Prefer static graphs for repeatability and auditability.

The **workflow graph is not the code graph**: workflow edges describe work dependencies; `codebase-memory-mcp` describes structural relationships in source code.
