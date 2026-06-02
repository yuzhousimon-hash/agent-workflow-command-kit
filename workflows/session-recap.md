---
id: session-recap
name: Session Recap
version: v1.0
summary: Convert a completed or paused session into reusable memory and artifact references.
triggers:
  - session recap
  - summarize work
  - create memory note
risk_level: medium
outputs:
  - session-recap.md
---

# Session Recap

## Purpose

Create a concise recap that captures what changed, what was learned, and what
should be reused later.

## When to use

- A meaningful work session is ending.
- A decision, command, artifact, or failure mode should be reusable.
- The user asks for a recap, handoff, or memory note.

## Inputs

- Objective and scope.
- Files or artifacts created.
- Commands run and verification results.
- Decisions, unresolved risks, and follow-up actions.

## Procedure

1. List the session's actual deliverables.
2. Separate facts from interpretations.
3. Record only reusable knowledge, not full chat logs.
4. Include paths or commands that prove the result.
5. Write `session-recap.md` or append to the project's chosen recap location.

## Output contract

The recap contains:

- objective
- deliverables with paths
- decisions and rationale
- verification evidence
- unresolved risks
- next actions

## Safety gates

- Do not store secrets, account IDs, personal data, or private customer context.
- If a memory system has explicit update rules, follow them instead of writing
  directly to canonical memory files.
- Keep quotes minimal and only when needed for evidence.

## Completion checks

- Every deliverable named in the recap has a path or external reference.
- Verification is separated from unverified claims.
- Follow-up actions are concrete.
