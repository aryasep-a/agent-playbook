---
name: experiment-design-statistics
description: "Designs controlled ML experiments with hypotheses, baselines, replication, uncertainty, and decision rules. Use when comparing models, data mixtures, hyperparameters, or training changes."
metadata:
  version: "1.0.0"
---

# Experiment Design and Statistics

## When to use / when not to use
Use before comparisons that drive technical decisions. Not for deterministic unit-test debugging.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. State one primary hypothesis and practical effect threshold before running.
2. Freeze data, tokenizer, evaluation code, and baseline.
3. Change one factor unless using a declared factorial design.
4. Choose seeds/sample size based on variance and minimum meaningful effect.
5. Report mean, spread, interval, and slice metrics.
6. Apply a predeclared decision rule; underpowered outcomes are inconclusive.

## Evidence required
Experiment matrix, config hashes, seeds, raw per-run metrics, sample size, uncertainty method, and stopping rule.

## Pitfalls
Selecting metrics after seeing results; repeated peeking; unequal token budgets; ignoring multiple comparisons or contamination.

## Verification
Another operator can reconstruct the comparison and conclusion follows the predeclared rule.

## Output format
Hypothesis / Metric / Baseline / Treatments / Controls / Sample plan / Results / Decision.
