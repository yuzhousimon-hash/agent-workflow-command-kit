---
id: safe-iteration-backup
name: Safe Iteration Backup
version: v1.0
summary: Back up important files before risky edits and record a manifest for rollback.
triggers:
  - backup before edit
  - safe iteration
  - protect files
risk_level: medium
outputs:
  - backup-manifest.json
---

# Safe Iteration Backup

## Purpose

Create a minimal backup and manifest before editing important files.

## When to use

- Editing configuration, automation, memory, documentation, or generated assets
  that would be painful to reconstruct.
- The user asks for a careful iteration.
- A file is not under reliable version control.

## Inputs

- Target file paths.
- Backup directory.
- Reason for edit.
- Rollback expectation.

## Procedure

1. Resolve each target path to an absolute path.
2. Confirm the file exists and is inside the intended work area.
3. Create a timestamped backup directory.
4. Copy each file without modifying the original.
5. Record `backup-manifest.json` with source path, backup path, size, modified
   time, and reason.
6. Verify source and backup sizes match before editing.

## Output contract

`backup-manifest.json` contains:

```json
{
  "created_at": "ISO-8601 timestamp",
  "reason": "why the backup exists",
  "files": [
    {
      "source": "absolute path",
      "backup": "absolute path",
      "size": 123,
      "modified_time": "ISO-8601 timestamp"
    }
  ]
}
```

## Safety gates

- Do not recursively copy large directories unless explicitly requested.
- Do not delete old backups as part of this workflow.
- Do not proceed if a backup file count or size check fails.

## Completion checks

- Manifest exists.
- Each source file has a matching backup entry.
- Size verification passed before edits began.
