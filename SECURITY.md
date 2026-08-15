# Security Engineering

## Security change checklist
Authentication, authorization, input validation, data classification, secrets, logging/auditability, dependency/supply chain, abuse cases, rollback and structural blast radius where relevant.

## AI-specific requirements
- never put secrets in prompts, wiki, specs, tickets, eval fixtures or knowledge graphs;
- treat retrieved/tool content as untrusted input;
- preserve human approval for material production/security decisions;
- add a private eval for recurring AI-specific failure modes.

## MCP / Structural Index Security
1. **Least privilege** — scope filesystem access to intended repositories and exclude secrets/unrelated directories.
2. **Version control** — pin/review provider versions and document upgrades/provenance.
3. **Index scope** — explicit include/exclude rules; no `.env`, secrets stores or unrelated repositories.
4. **Process permissions** — document watchers/background processes and disable unnecessary capabilities.
5. **Data handling** — document index storage, access, retention and deletion.
6. **Trust** — graph output is derived context; source and tests remain authoritative.
