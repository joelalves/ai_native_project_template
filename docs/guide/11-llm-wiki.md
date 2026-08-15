[← Back to guide index](README.md)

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

