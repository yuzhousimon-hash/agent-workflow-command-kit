# Contributing

Contributions should improve workflow reliability, validation, or portability.

## Rules

- Keep workflow files generic. Do not include client names, personal paths,
  account IDs, secrets, or private business context.
- Add a completion check for every new workflow.
- Add a safety gate when a workflow could publish data, send messages, delete
  files, change production state, or expose credentials.
- Run `python scripts/validate_workflows.py` before opening a pull request.

## Workflow file checklist

- Frontmatter includes `id`, `name`, `version`, `summary`, `triggers`,
  `risk_level`, and `outputs`.
- Body includes the required sections validated by the script.
- Output contract names the exact artifact to create.
- Completion checks are observable from files, command output, or runtime state.
