#!/usr/bin/env python3
"""Validate workflow templates for structure and low-risk publication."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / "workflows"
SCHEMA_PATH = ROOT / "schemas" / "workflow.schema.json"

REQUIRED_HEADINGS = [
    "## Purpose",
    "## When to use",
    "## Inputs",
    "## Procedure",
    "## Output contract",
    "## Safety gates",
    "## Completion checks",
]

SENSITIVE_PATTERNS = [
    r"[A-Z]:\\",
    "-----"
    + r"BEGIN (RSA |OPENSSH |EC |DSA )?"
    + r"PRIVATE KEY-----",
    "g" + r"ho_[A-Za-z0-9_]{20,}",
    "s" + r"k-[A-Za-z0-9_-]{20,}",
    "A" + r"KIA[0-9A-Z]{16}",
    r"password\s*[:=]",
    r"secret\s*[:=]",
    r"token\s*[:=]",
    r"passport",
    r"government id",
]


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing YAML frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("unterminated YAML frontmatter")
    raw = text[4:end]
    body = text[end + 5 :]
    meta: dict[str, object] = {}
    current_key: str | None = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  - ") and current_key:
            meta.setdefault(current_key, [])
            value = line[4:].strip()
            assert isinstance(meta[current_key], list)
            meta[current_key].append(value)
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        current_key = key
        if value == "":
            meta[key] = []
        else:
            meta[key] = value
    return meta, body


def validate_meta(meta: dict[str, object], schema: dict[str, object]) -> list[str]:
    errors: list[str] = []
    required = schema["required"]
    assert isinstance(required, list)
    for key in required:
        if key not in meta:
            errors.append(f"missing metadata: {key}")
    if "id" in meta and not re.match(r"^[a-z0-9-]+$", str(meta["id"])):
        errors.append("id must be lowercase hyphen-case")
    if "version" in meta and not re.match(r"^v[0-9]+\.[0-9]+$", str(meta["version"])):
        errors.append("version must look like v1.0")
    if "risk_level" in meta and meta["risk_level"] not in {"low", "medium", "high"}:
        errors.append("risk_level must be low, medium, or high")
    for list_key in ("triggers", "outputs"):
        if list_key in meta and not isinstance(meta[list_key], list):
            errors.append(f"{list_key} must be a list")
        if list_key in meta and isinstance(meta[list_key], list) and not meta[list_key]:
            errors.append(f"{list_key} must not be empty")
    return errors


def main() -> int:
    schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
    errors: list[str] = []
    files = sorted(WORKFLOW_DIR.glob("*.md"))
    if not files:
        errors.append("no workflow files found")

    for path in files:
        text = path.read_text(encoding="utf-8")
        try:
            meta, body = parse_frontmatter(text)
        except ValueError as exc:
            errors.append(f"{path.relative_to(ROOT)}: {exc}")
            continue

        for error in validate_meta(meta, schema):
            errors.append(f"{path.relative_to(ROOT)}: {error}")

        for heading in REQUIRED_HEADINGS:
            if heading not in body:
                errors.append(f"{path.relative_to(ROOT)}: missing heading {heading}")

        for pattern in SENSITIVE_PATTERNS:
            if re.search(pattern, text, flags=re.IGNORECASE):
                errors.append(
                    f"{path.relative_to(ROOT)}: sensitive pattern matched: {pattern}"
                )

    if errors:
        print("Validation failed:")
        for error in errors:
            print(f"- {error}")
        return 1

    print(f"Validation passed: {len(files)} workflow files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
