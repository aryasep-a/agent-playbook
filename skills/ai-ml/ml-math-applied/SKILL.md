---
name: ml-math-applied
description: "Applies tensor, probability, optimization, and transformer math to concrete ML decisions. Use when deriving model formulas, checking tensor dimensions, loss scaling, gradients, or numerical stability."
metadata:
  version: "1.0.0"
---

# Applied ML Mathematics

## When to use / when not to use
Use for derivations affecting implementation, training stability, memory, or evaluation. Not a substitute for profiling.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Define symbols, dimensions, units, and per-example/per-token/per-rank/global scope.
2. Derive before substituting values and check dimensional consistency.
3. Work a hand-checkable numeric case against a deterministic script or reference implementation.
4. State loss reduction, masking, and accumulation semantics.
5. Separate exact identities from approximations.

## Evidence required
Derivation, dimensions/units, known-answer calculation, test output, and implementation/version reference.

## Pitfalls
Confusing mean and sum loss; multiplying by world size twice; mixing bytes and GiB; treating 6ND as exact for every architecture; assuming low-precision softmax is stable.

## Verification
A hand-computed case matches the script, dimensions balance, and boundary cases are tested.

## Output format
Claim / Definitions / Derivation / Numeric check / Assumptions / Unknowns / Evidence.
See [numeric checks](references/numeric-checks.md) for dimensional analysis, 6ND limits, memory units, and mixed-precision stability notes.
