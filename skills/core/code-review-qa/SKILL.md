---
name: code-review-qa
description: "Reviews a diff for correctness, security, edge cases, maintainability, and unintended scope changes. Use when reviewing a patch before merge, after refactoring, or when auditing another agent's changes."
metadata:
  version: "1.0.0"
---

# Code Review QA

## When to use / when not to use
**Use when:** A patch, PR, commit, or release candidate needs independent review.
**Do not use when:** No changes exist to inspect and the request is to explore options only.

## Inputs
- Base and head revisions.
- Task requirements and relevant architecture contracts.
- Test results and known risk areas.

## Procedure
1. Read the diff and changed call paths, then inspect surrounding code for hidden contracts.
2. Check correctness, error paths, input validation, resource use, security, and backward compatibility.
3. Verify tests exercise the changed behavior and challenge suspicious assumptions.
4. Report findings by severity with file/line and concrete impact; avoid style-only noise unless required by repo standards.

## Evidence required
Exact diff, file:line findings, test outputs, and evidence of regression or contract violations.

## Pitfalls
Reviewing only the patch without callers; approving based on green tests alone; speculative findings without a path to impact.

## Verification
No unresolved critical/high findings; each accepted risk has owner, rationale, and verification.

## Output format
Findings / Severity / Location / Impact / Reproduction or evidence / Required action / Residual risk.
