#!/usr/bin/env python3
from pathlib import Path
import sys
required=['PROJECT.md','CONTEXT.md','AGENTS.md','AI_PRINCIPLES.md','AI_ARCHITECTURE.md','docs/adr','docs/specs','docs/tickets','wiki','evals','ai/orchestration','ai/context-fabric','ai/context-fabric/RETRIEVAL_POLICY.md','ai/context-fabric/FRESHNESS_POLICY.md','ai/context-fabric/providers/codebase-memory-mcp','ai/context-fabric/providers/graphify']
missing=[p for p in required if not Path(p).exists()]
if missing:
    print('Missing required project artifacts:')
    [print('-',x) for x in missing]
    sys.exit(1)
print('AI-native project structure V2: OK')
