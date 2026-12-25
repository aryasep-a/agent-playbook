---
name: systematic-debugging
description: "Reproduces and isolates bugs before applying the smallest verified fix. Use when an error occurs, tests fail, loss becomes NaN, throughput changes, or output differs from expectation."
metadata:
  version: "1.0.0"
---

# Systematic Debugging

## When to use / when not to use
**Use when:** There is an observable failure, regression, anomaly, or unexplained performance change.
**Do not use when:** The request is feature design without an existing failure to diagnose.

## Inputs
- Exact error, failing test, or anomalous metric.
- Reproduction command, inputs, versions, environment, and recent changes.
- Expected versus actual behavior.

## Procedure
1. Capture the failure and reduce it to the smallest reproducible case.
2. Form ranked hypotheses and design one discriminating experiment per hypothesis.
3. Inspect the failing boundary and root cause before changing code.
4. Apply one focused fix, add a regression test, then rerun the full relevant gate.

## Evidence required
Unmodified failure output, reproduction steps, source lines, hypothesis result, diff, and regression test output.

## Pitfalls
Changing several variables at once; masking an exception; rerunning without preserving seeds or inputs; fixing symptoms only.

## Verification
The original failure reproduces before the fix and disappears after it; neighboring behavior remains intact.

## Output format
Symptom / Reproduction / Root cause / Fix / Regression evidence / Remaining risk.

See [debugging playbook](references/debugging-playbook.md) for the detailed checklist and source notes.
