---
id: environment-check
name: Environment Check
version: v1.0
summary: Verify local dependencies, services, credentials presence, and network readiness before agent work starts.
triggers:
  - environment check
  - readiness check
  - preflight
risk_level: low
outputs:
  - environment-report
---

# Environment Check

## Purpose

Confirm that the local environment can support the requested agent work before
starting expensive or fragile operations.

## When to use

- Work depends on local runtimes, browser automation, API access, or a dev
  server.
- A previous run failed due to missing dependencies.
- The user asks whether the environment is ready.

## Inputs

- Required commands or tools.
- Required services or ports.
- Required environment variables by name only.
- Network endpoints if relevant.

## Procedure

1. List required checks before running commands.
2. Verify command availability and versions.
3. Verify service or port state when needed.
4. Verify required environment variables exist without printing values.
5. Run small connectivity checks when the task needs external access.
6. Report pass, warn, or block for each check.

## Output contract

Return an environment report:

```markdown
# Environment Report

## Verdict
ready | ready with warnings | blocked

## Checks
- pass/warn/block: <check> - <evidence>

## Required Fixes
- <action>
```

## Safety gates

- Do not print secret values.
- Do not restart services, change proxies, or modify system configuration
  unless explicitly requested.
- Do not run long or destructive diagnostics as readiness checks.

## Completion checks

- Every required dependency has a pass, warn, or block result.
- Blockers include exact remediation steps.
- Secret values are not present in the report.
