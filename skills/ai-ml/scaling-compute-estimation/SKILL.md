---
name: scaling-compute-estimation
description: "Estimates token budgets, training FLOPs, steps, throughput, and compute cost using explicit formulas and units. Use when sizing a pretraining run, selecting a token target, or comparing model scale."
metadata:
  version: "1.0.0"
---

# Scaling and Compute Estimation

## When to use / when not to use
**Use when:** A run needs a token budget, compute estimate, step count, throughput target, or capacity comparison.
**Do not use when:** An actual benchmark is requested; estimates cannot substitute for measurement.

## Inputs
- Parameter count N and target token count D, or batch/sequence/step inputs.
- World size, accumulation, and per-device microbatch.
- Optional measured throughput and hardware budget.

## Procedure
1. Run ${HERMES_SKILL_DIR}/scripts/token_flops_budget.py --parameters 100000000 --steps 100 --microbatch 2 --sequence 512 --accumulation 4 --world-size 8 for a deterministic estimate. Calculate global tokens per optimizer step as microbatch × sequence × accumulation × world size.
2. Estimate dense-transformer training compute with the stated approximation 6 × N × D and label it as an approximation.
3. Estimate steps from total tokens and global tokens per step; check integer truncation and partial batches.
4. Convert units consistently and keep measured throughput separate from theoretical FLOPs.

## Evidence required
Script command/output, N and D definitions, units, step calculation, and hardware assumptions.

## Pitfalls
Omitting world size; counting epochs as tokens without actual tokenizer counts; treating 6ND as exact for every architecture; mixing TFLOP/s with FLOP/s.

## Verification
Known-answer calculation and token accounting agree; theoretical estimate is clearly separated from measured runtime.

## Output format
N / D / Global tokens per step / Steps / 6ND FLOPs / Assumptions / Measured comparison.

See [compute estimation](references/compute-estimation.md) for the detailed checklist and source notes.

Run the bundled [token and FLOPs calculator](scripts/token_flops_budget.py) through ${HERMES_SKILL_DIR}/scripts/token_flops_budget.py with the actual per-rank microbatch and world size.
Bundled executable: `${HERMES_SKILL_DIR}/scripts/token_flops_budget.py` ([source](scripts/token_flops_budget.py)).
