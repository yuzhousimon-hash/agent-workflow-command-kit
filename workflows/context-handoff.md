---
id: context-handoff
name: Context Handoff
version: v1.0
summary: Create a compact handoff document so another agent can continue work without losing state.
triggers:
  - handoff
  - switch agents
  - continue later
risk_level: low
outputs:
  - @HANDOFF.md
---

# Context Handoff

## Purpose

Create `@HANDOFF.md` in the current project root with enough current-state
evidence for another agent or future session to continue.

## When to use

- The current session is ending before the work is complete.
- Work is moving to another AI agent, IDE, branch, or machine.
- The user asks to continue later without re-explaining context.

## Inputs

- Current objective.
- Current worktree path.
- Recent file changes.
- Known blockers, failed attempts, and next action.

## Procedure

1. Inspect current state: worktree status, relevant files, latest logs, and any
   active plan or TODO list.
2. Identify the exact current objective and do not narrow it to completed work.
3. List the latest modified files with why they matter.
4. Record known traps: failed commands, rejected approaches, flaky tests, and
   assumptions that need verification.
5. Write `@HANDOFF.md` with the template below.

```markdown
# AI Handoff: <project or task>

## Objective
<Original objective in one paragraph.>

## Current State
- Worktree: <path>
- Branch/status: <summary>
- Completed: <evidence-backed bullets>
- In progress: <specific current step>

## Files and Artifacts
- `<path>`: <what changed and why>

## Verification
- Passed: <commands or checks>
- Not yet verified: <gaps>

## Known Traps
- <failed attempt, blocker, or risk>

## Next Action
1. <single highest-value next step>
2. <next step after that>
```

## Output contract

- `@HANDOFF.md` exists in the project root.
- It names the objective, state, files, verification, traps, and next action.
- It contains evidence from the current worktree, not only remembered context.

## Safety gates

- Do not include secrets, personal data, tokens, private URLs, or credentials.
- Do not publish or send the handoff externally without confirmation.
- Do not claim tests passed unless command output was inspected.

## Completion checks

- The file exists at `@HANDOFF.md`.
- A fresh agent can identify the first next action without asking for context.
- The handoff includes at least one current-state evidence source.
