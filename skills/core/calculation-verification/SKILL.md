---
name: calculation-verification
description: "Verifies engineering and ML calculations with executable arithmetic, dimensional analysis, and known-answer cases. Use when estimating parameters, memory, tokens, FLOPs, throughput, cost, or capacity."
metadata:
  version: "1.0.0"
---

# Calculation Verification

## When to use / when not to use
**Use when:** A numeric result affects a design, resource decision, benchmark, or public claim.
**Do not use when:** The user requests a qualitative explanation and no numeric conclusion is needed.

## Inputs
- Formula and variable definitions.
- Units, input values, assumptions, and precision.
- At least one small case with a known answer.

## Procedure
1. Write the formula and define units before calculating.
2. Implement the formula in a deterministic script rather than mental arithmetic.
3. Test zero, boundary, and known-answer cases; inspect rounding and overflow behavior.
4. Compare an independent hand calculation or second implementation for consequential estimates.

## Evidence required
Script source, command line, exact output, units, assumptions, and known-answer test output.

## Pitfalls
Mixing GB with GiB; counting global tokens without world size; using approximate FLOPs as an exact training budget.

## Verification
Known-answer and edge-case tests pass, units reconcile, and approximation boundaries are stated.

## Output format
Inputs / Formula / Units / Command / Result / Assumptions / Confidence.
