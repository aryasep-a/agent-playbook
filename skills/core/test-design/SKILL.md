---
name: test-design
description: "Designs unit, integration, smoke, regression, and acceptance tests around real contracts and failure boundaries. Use when implementing a feature, fixing a bug, validating data, or adding a release gate."
metadata:
  version: "1.0.0"
---

# Test Design

## When to use / when not to use
**Use when:** A code or data change needs a repeatable correctness check.
**Do not use when:** The task is purely editorial and cannot change behavior or data.

## Inputs
- Expected behavior and public contracts.
- Boundary values, failure modes, and regression risks.
- Available test runner and repository test conventions.

## Procedure
1. Derive tests from acceptance criteria and observable contracts.
2. Cover the smallest unit, cross-component integration, and end-to-end smoke path that can fail independently.
3. Add edge, invalid-input, idempotency, rollback, and regression cases where relevant.
4. Use fixtures with known expected results; ensure tests fail before a fix when practical.

## Evidence required
Test code, fixture provenance, command output, coverage of critical branches, and known-answer expectations.

## Pitfalls
Testing only happy paths; assertions that mirror implementation instead of contract; mocks that remove the behavior under test.

## Verification
Tests catch a deliberately introduced regression and pass on the intended implementation.

## Output format
Contract / Test matrix / Fixtures / Command / Result / Gaps.
