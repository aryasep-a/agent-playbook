---
name: requirement-clarification
description: "Resolves missing acceptance criteria, constraints, and ambiguous instructions while using safe, recorded assumptions when clarification is not essential. Use when a task has unclear scope, behavior, interface, or success conditions."
metadata:
  version: "1.0.0"
---

# Requirement Clarification

## When to use / when not to use
**Use when:** Two interpretations would produce materially different code, data handling, cost, or risk.
**Do not use when:** The intent is clear enough to proceed and remaining uncertainty can be isolated behind a reversible assumption.

## Inputs
- User-stated outcome and explicit constraints.
- Current behavior and relevant repository contracts.
- Decision-changing unknowns, not every possible preference.

## Procedure
1. Restate the observable outcome and non-goals.
2. Identify only ambiguities that change implementation or verification.
3. Ask one focused question when proceeding would be unsafe or likely wrong.
4. Otherwise choose the least surprising reversible assumption and mark it ASSUMPTION.

## Evidence required
Acceptance criteria, existing behavior, source requirements, and recorded assumptions.

## Pitfalls
Asking many low-value questions; silently choosing an irreversible interpretation; turning unknown preferences into requirements.

## Verification
The chosen interpretation is explicit and the verification checks the user-visible outcome.

## Output format
Requirement / Acceptance criteria / Constraints / Assumption or question / Unknown.
