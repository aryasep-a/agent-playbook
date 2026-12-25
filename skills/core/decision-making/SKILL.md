---
name: decision-making
description: "Chooses among implementation or research options using explicit criteria, evidence, trade-offs, and revisit triggers. Use when selecting an architecture, tool, library, workflow, or delivery path."
metadata:
  version: "1.0.0"
---

# Decision Making

## When to use / when not to use
**Use when:** Two or more viable options have materially different cost, risk, maintainability, or performance.
**Do not use when:** The user has already fixed the decision and only asks for implementation.

## Inputs
- Decision owner and required outcome.
- Hard constraints and evaluation criteria.
- Candidate options, evidence, and unknowns.

## Procedure
1. Separate non-negotiable constraints from scored preferences.
2. Include the current approach or no-new-dependency option as a baseline.
3. Compare options using the same criteria and identify reversibility, migration cost, and operational risk.
4. Choose the smallest option supported by evidence; record why alternatives were rejected and what new evidence would reopen the decision.

## Evidence required
Decision matrix, source links or tests, compatibility data, cost assumptions, and identified risks.

## Pitfalls
Invented weights; ignoring switching costs; presenting a preference as evidence; optimizing an unmeasured metric.

## Verification
Another engineer can explain the selection and identify the evidence that would change it.

## Output format
Decision / Constraints / Options / Evidence / Trade-offs / Risks / Choice / Revisit trigger.
