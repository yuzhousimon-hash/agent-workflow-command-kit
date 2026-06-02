# Agent Workflow Command Kit

Reusable workflow templates for AI coding agents that need to preserve context,
resume work, audit deliverables, and turn rough ideas into executable prompts.

This kit is designed for agent operators who care about three outcomes:

- no lost context when work moves between sessions or tools
- no accidental publication of sensitive data
- no "almost done" deliverables that cannot be verified

## What is included

| Workflow | Use it when | Output |
| --- | --- | --- |
| `context-handoff` | another agent or session must continue work | `@HANDOFF.md` |
| `state-pickup` | an agent resumes an existing worktree | pickup report and first action |
| `session-recap` | work should become reusable memory | recap artifact and knowledge note |
| `adversarial-audit` | an artifact needs red-team review | audit report and fix list |
| `prompt-brief-builder` | a rough idea needs a paste-ready prompt | prompt brief |
| `safe-iteration-backup` | important files will be changed | backup manifest |
| `environment-check` | agent work depends on local services | readiness report |

## Repository layout

```text
workflows/                    # Workflow templates
schemas/workflow.schema.json   # Metadata contract
scripts/validate_workflows.py  # Local validator
skills/agent-workflow-operator # Optional Codex skill entry point
examples/workflow.manifest.json
docs/codex-for-oss-application-draft.md
```

## Quick start

1. Copy the workflow that matches the job.
2. Replace the placeholder fields in the `Inputs` section.
3. Run the workflow exactly until its completion checks pass.
4. Keep the resulting artifact in the project root or session directory.

Validate the pack:

```bash
python scripts/validate_workflows.py
```

## Design principles

- Outcome first: every workflow starts with a concrete artifact.
- Evidence over memory: agents inspect the current worktree before claiming state.
- Small contracts: each workflow has a trigger, input contract, output contract, and completion checks.
- Safety gates: external publication, account actions, secrets, and destructive changes require explicit confirmation.
- Progressive disclosure: load only the workflow needed for the current job.

## Using as a Codex skill

Copy `skills/agent-workflow-operator` into your Codex skills directory, or point
your agent at that folder. The skill routes requests to the workflow templates
without loading the whole repository into context.

## License

MIT
