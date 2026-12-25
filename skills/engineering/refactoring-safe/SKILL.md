---
name: refactoring-safe
description: "Restructures code while preserving observable behavior and limiting regression risk. Use when extracting modules, renaming interfaces, simplifying logic, or reducing duplication."
metadata:
  version: "1.0.0"
---

# Safe Refactoring

## When to use / when not to use
Use when structure needs improvement without intentional behavior change. Separate refactoring from features where possible.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Capture baseline tests and observable behavior.
2. Identify one seam and its callers.
3. Add characterization tests where behavior is under-specified.
4. Make small mechanical changes and preserve interfaces or adapters.
5. Run targeted tests after each step and full gates before commit.
6. Compare outputs, performance-sensitive paths, and public API diff.

## Evidence required
Baseline/final tests, diff, caller map, characterization tests, API compatibility check.

## Pitfalls
Behavior change disguised as cleanup; giant rename diffs; deleting apparently unused code without runtime evidence; weak snapshots.

## Verification
Behavior tests pass unchanged, public contracts remain compatible, diff is limited to refactor.

## Output format
Goal / Baseline / Seam / Steps / Compatibility / Tests / Diff / Risks.
