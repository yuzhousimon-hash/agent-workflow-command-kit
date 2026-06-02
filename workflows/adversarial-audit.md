---
id: adversarial-audit
name: Adversarial Audit
version: v1.0
summary: Review an artifact for bugs, weak claims, missing evidence, and unsafe actions before delivery.
triggers:
  - audit
  - review
  - red team
risk_level: medium
outputs:
  - audit-report.md
---

# Adversarial Audit

## Purpose

Stress-test an artifact before it is delivered or published.

## When to use

- A code change, document, analysis, or presentation is nearly ready.
- The artifact may affect users, money, reputation, compliance, or external
  publication.
- The user asks for review, audit, or red-team feedback.

## Inputs

- Target artifact path or URL.
- Intended audience.
- Success criteria.
- Known constraints and prohibited claims.

## Procedure

1. Identify the artifact type and risk level.
2. Inspect the artifact directly.
3. Run four passes:
   - Structure: missing sections, broken logic, wrong scope.
   - Evidence: unsupported claims, weak sources, stale data.
   - Attack: how a skeptical reviewer would object.
   - Purge: filler language, unsafe content, secrets, and contradictions.
4. Produce findings ordered by severity.
5. If authorized, fix low-risk issues and rerun the relevant checks.

## Output contract

Write or return an audit report:

```markdown
# Audit Report

## Verdict
pass | fix before release | block

## Critical Findings
- <severity> <location> <problem> <impact> <fix>

## Evidence
- <file, line, command, source, or screenshot>

## Required Fixes
- <ordered actions>

## Residual Risk
- <what remains uncertain>
```

## Safety gates

- Do not edit high-risk artifacts without confirmation unless the user already
  asked for fixes.
- Do not invent evidence.
- Do not suppress material risks to make delivery look complete.

## Completion checks

- Findings are grounded in inspected artifact locations.
- The verdict matches the severity of findings.
- Residual risk is explicit.
