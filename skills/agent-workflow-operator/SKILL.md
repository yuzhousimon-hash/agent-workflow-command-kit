---
name: agent-workflow-operator
description: Use when an AI agent needs a structured workflow for handoff, pickup, session recap, audit, prompt building, safe iteration, or environment readiness checks.
---

# Agent Workflow Operator

Use this skill to select and run one workflow from this repository. Load only the
workflow file needed for the current request.

## Routing

- Handoff or transfer: read `workflows/context-handoff.md`.
- Resume or pickup: read `workflows/state-pickup.md`.
- End-of-session recap: read `workflows/session-recap.md`.
- Review or red-team audit: read `workflows/adversarial-audit.md`.
- Turn a rough idea into a prompt: read `workflows/prompt-brief-builder.md`.
- Change important files safely: read `workflows/safe-iteration-backup.md`.
- Check local readiness: read `workflows/environment-check.md`.

## Rules

1. Inspect current state before relying on remembered state.
2. Produce the workflow's named output artifact.
3. Stop before destructive changes, external publication, account actions,
   secrets exposure, or production changes unless the user explicitly confirms.
4. Run `python scripts/validate_workflows.py` after editing workflow files.
