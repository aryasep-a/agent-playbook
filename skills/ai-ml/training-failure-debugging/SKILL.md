---
name: training-failure-debugging
description: "Diagnoses NaN loss, divergence, OOM, loss spikes, poor GPU utilization, data stalls, and resume failures in ML training. Use when a run becomes unstable, slow, or stops making valid progress."
metadata:
  version: "1.0.0"
---

# Training Failure Debugging

## When to use / when not to use
**Use when:** Training metrics or runtime behavior deviates from a defined baseline or numerical invariant.
**Do not use when:** A model design decision is being made before any run exists.

## Inputs
- Exact step, loss/grad/norm logs, stack trace, and last good checkpoint.
- Resolved config, hardware inventory, data batch identity, and software versions.
- Reproduction seed and resource telemetry.

## Procedure
1. Stop the run safely and preserve logs/checkpoint before changing anything.
2. Classify numerical, data, kernel, memory, communication, or I/O failure.
3. Reproduce on a fixed batch; inspect non-finite activations/gradients, LR, dtype, mask, and data IDs.
4. Change one variable, test a short controlled run, then document whether the hypothesis was confirmed.

## Evidence required
Step-level logs, exact batch, hardware telemetry, checkpoint hashes, minimal reproducer, and before/after results.

## Pitfalls
Lowering LR or disabling optimizations without diagnosis; losing the failing batch; restarting from the wrong optimizer state; hiding skipped steps.

## Verification
Root cause is tied to a reproducible observation and the mitigation passes a controlled regression run.

## Output format
Failure / Last good state / Reproduction / Hypotheses / Root cause / Fix / Regression / Remaining risk.

See [training triage](references/training-triage.md) for the detailed checklist and source notes.
