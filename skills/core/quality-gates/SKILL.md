---
name: quality-gates
description: "Defines and runs repository quality gates for lint, type checks, tests, dependency audits, and release criteria. Use when preparing a PR, enabling CI, or deciding whether a change may merge."
metadata:
  version: "1.0.0"
---

# Quality Gates

## When to use / when not to use
**Use when:** A patch must pass automated checks before review, merge, or release.
**Do not use when:** The project has no executable code and no measurable automated gate is applicable.

## Inputs
- Repository scripts and supported runtime versions.
- Required checks and severity policy.
- Existing CI workflow and local developer commands.

## Procedure
1. Inspect current project configuration instead of inventing commands.
2. Select fast mandatory gates and slower scheduled gates separately.
3. Run the same core checks locally and in CI with pinned runtime/dependencies.
4. Fail loudly on missing config, skipped checks, or silent fallback; publish exact results.

## Evidence required
CI YAML, invoked commands, exit codes, dependency/runtime versions, and job logs.

## Pitfalls
A green job that skipped tests; CI/local command drift; unpinned runtime; non-blocking failures presented as mandatory.

## Verification
A deliberate failing test causes a non-zero CI result and every mandatory check is visible in the workflow.

## Output format
Gate / Trigger / Command / Required status / Result / Exception policy.
