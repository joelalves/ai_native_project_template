# RTK / Token-Efficient Shell Policy

## Role
**Token-Efficient Tool/Shell Output**

`codebase-memory-mcp` reduces unnecessary code-exploration context. RTK reduces unnecessary command/log output context.

Use filters/wrappers for noisy test runners, package managers, git output, builds, linters and container logs where appropriate.

Rules:
1. never hide non-zero exit codes;
2. preserve actionable errors and file/line references;
3. preserve enough context to diagnose failures;
4. fall back to raw output when compression is insufficient;
5. measure token savings separately from correctness.
