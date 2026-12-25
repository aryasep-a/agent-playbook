---
name: self-verification
description: "Checks that the requested outcome, files, tests, and claims actually match before reporting completion. Use when verifying the final result of a consequential code, data, or research task."
metadata:
  version: "1.0.0"
---

# Self Verification

## When to use / when not to use
**Use when:** Before stating a task is complete or handing off a change.
**Do not use when:** A preliminary progress note clearly labeled as incomplete.

## Inputs
- Original request and acceptance criteria.
- Diff, generated artifacts, and all relevant command outputs.
- Explicit list of checks not run.

## Procedure
1. Re-read the request and trace every deliverable to a file or result.
2. Inspect the final diff for scope, secrets, generated junk, and missing docs.
3. Rerun relevant tests after the last edit and capture unedited output.
4. Verify remote PR/CI/deploy state independently; mark anything unavailable as not verified.

## Evidence required
Final diff, command stdout/stderr and exit status, CI URL/status, and artifact checks.

## Pitfalls
Trusting prior run output after later edits; assuming a file upload succeeded; saying 'done' when CI is pending.

## Verification
Every acceptance item has a current evidence pointer or an explicit not-done marker.

## Output format
Acceptance item / Evidence / Status / Unknown / Final state.
