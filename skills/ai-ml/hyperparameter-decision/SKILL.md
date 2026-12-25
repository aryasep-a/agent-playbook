---
name: hyperparameter-decision
description: "Selects ML hyperparameters using compute-aware search, stable baselines, and stopping criteria. Use when choosing learning rate, batch size, schedule, weight decay, warmup, or optimizer settings."
metadata:
  version: "1.0.0"
---

# Hyperparameter Decision

## When to use / when not to use
Use when training depends on tunable parameters. Do not tune around unresolved data or implementation bugs.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Verify data, tokenizer, loss masking, precision, and accumulation first.
2. Choose plausible ranges from model/optimizer scale and prior evidence.
3. Tune learning rate and effective batch first with fixed token budget and evaluation.
4. Track loss, gradient norm, throughput, tokens seen, and divergence.
5. Confirm finalists at comparable tokens with an independent seed.

## Evidence required
Search space, run configs/hashes, seeds, token budgets, curves, evaluation metrics, compute consumed.

## Pitfalls
Comparing different tokens seen; changing LR and batch together; selecting a noisy minimum; ignoring warmup fraction after changing total steps.

## Verification
Selected settings beat baseline on declared metrics at comparable compute and remain stable on confirmation.

## Output format
Baseline / Search space / Budget / Runs / Curves / Selection / Confirmation / Caveats.
