---
name: claim-verification
description: "Tests whether technical, numerical, compatibility, benchmark, and license claims are true within stated conditions. Use when a proposal, README, issue, paper, or answer contains a claim that may be wrong."
metadata:
  version: "1.0.0"
---

# Claim Verification

## When to use / when not to use
**Use when:** A claim can change architecture, safety, compatibility, cost, benchmark conclusions, or release messaging.
**Do not use when:** The statement is an explicitly labeled idea or preference, not a factual assertion.

## Inputs
- Exact claim in atomic form.
- Conditions under which it is supposed to hold.
- Best available primary evidence and a testable counterexample.

## Procedure
1. Separate compound claims into individually testable statements.
2. Define what observation would confirm and falsify each statement.
3. Inspect primary sources and run a minimal reproduction when behavior is executable.
4. Record contradictions and narrow the claim rather than smoothing over them.

## Evidence required
Source excerpts, minimal reproducer, test output, measurement method, and applicable version/environment.

## Pitfalls
Confirmation bias; changing the claim after seeing results; treating one successful run as a universal guarantee.

## Verification
The evidence supports the exact wording and scope; contradictions and untested conditions are preserved.

## Output format
Claim / Evidence / Confidence / Unknown / Scope limitation.
