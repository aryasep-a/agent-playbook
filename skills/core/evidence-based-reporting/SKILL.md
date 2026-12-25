---
name: evidence-based-reporting
description: "Reports completed work, failures, and remaining uncertainty using inspectable evidence and calibrated confidence. Use when producing a status update, audit, release report, or completion summary."
metadata:
  version: "1.0.0"
---

# Evidence Based Reporting

## When to use / when not to use
**Use when:** A user needs to know what changed, what was verified, and what remains incomplete.
**Do not use when:** The response is casual brainstorming with no operational result or factual status claim.

## Inputs
- Change list or task scope.
- Actual test, benchmark, CI, or deployment output.
- Open risks and unsupported claims.

## Procedure
1. Separate completed work from planned or deferred work.
2. Quote exact commands and summarize their unedited exit results.
3. Tie conclusions to commits, files, logs, or source references.
4. State failures, skipped checks, and unknowns without converting them into success language.

## Evidence required
Diff summary, command output, CI run URL/status, commit SHA, and evidence references.

## Pitfalls
Claiming CI is green from local tests; reporting planned work as shipped; hiding flaky or skipped tests.

## Verification
Every completion statement can be traced to current-run evidence; unfinished work is visibly separated.

## Output format
✅ Proven / ⚠️ Not done / Evidence / Risks / Unknown.
