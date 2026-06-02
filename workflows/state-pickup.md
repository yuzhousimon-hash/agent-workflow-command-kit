---
id: state-pickup
name: State Pickup
version: v1.0
summary: Resume an existing project by reading handoff notes and verifying current worktree evidence.
triggers:
  - pickup
  - resume work
  - read handoff
risk_level: low
outputs:
  - pickup-report
---

# State Pickup

## Purpose

Resume work from a prior session with minimal context loss and a concrete first
action.

## When to use

- A project has an existing handoff, TODO, or interrupted task.
- The user asks the agent to continue work.
- The worktree may have changed since the last summary.

## Inputs

- Project root.
- Optional `@HANDOFF.md`.
- Git status, recent commits, and relevant test output.

## Procedure

1. Read `@HANDOFF.md` if it exists.
2. Inspect current state: `git status`, recent commit history, and the files
   named in the handoff.
3. Compare handoff claims against current evidence.
4. Identify the highest-value next action that still serves the original
   objective.
5. Report pickup state in a short block, then start the first action when safe.

## Output contract

Return a pickup report with:

- objective
- trusted evidence
- stale or contradicted handoff claims
- first next action
- safety gates before writing or publishing

## Safety gates

- Do not assume the handoff is current.
- Do not overwrite uncommitted work without explicit confirmation.
- Do not run destructive commands as part of pickup.

## Completion checks

- Current state was inspected.
- The first next action is explicit and executable.
- Any mismatch between handoff and worktree is reported.
