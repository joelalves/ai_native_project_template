[← Back to guide index](README.md)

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

