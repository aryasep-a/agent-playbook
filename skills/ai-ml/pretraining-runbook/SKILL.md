---
name: pretraining-runbook
description: "Runs decoder-model pretraining from sanity checks through stable checkpointed training with token-based scheduling and hardware-aware precision. Use when starting, extending, or resuming a causal-LM pretraining run."
metadata:
  version: "1.0.0"
---

# Pretraining Runbook

## When to use / when not to use
**Use when:** A new or resumed pretraining job is being configured or launched.
**Do not use when:** The task is SFT, preference optimization, or pure inference.

## Inputs
- Real config and exact CLI invocation.
- Model/data/tokenizer revisions, global token batch, sequence length, and optimizer schedule.
- GPU architecture, VRAM, driver, framework, and attention backend.

## Procedure
1. Validate data, tokenizer, architecture, config schema, and one-batch forward/backward before a long run.
2. Overfit one small batch, then run a short fixed-token pilot and inspect loss, gradients, throughput, and memory.
3. Choose mixed precision based on hardware: BF16 only when supported; otherwise FP16 autocast with GradScaler. Keep sensitive normalization and loss/logit accumulation in FP32; use chunked cross-entropy when full logits exceed VRAM.
4. Verify attention backend compatibility; FlashAttention-2 CUDA requires Ampere/Ada/Hopper in the upstream supported path, so older GPUs need an explicit supported fallback such as SDPA or another tested kernel.
5. Set token-based warmup/decay, gradient clipping, checkpoint cadence, and validation gates; record resolved config and tokens_seen.

## Evidence required
Actual config file and invocation, one-batch test, pilot logs, GPU inventory, precision/backend decision, token counts, and checkpoint metadata.

## Pitfalls
Assuming BF16 on unsupported GPU; FP16 without scaling; loss computed in low precision; FA2 on Turing; silent fallback; launching before overfit sanity check.

## Verification
A fixed-config short run completes with finite loss/gradients, expected token accounting, successful checkpoint save/resume, and no unreported backend change.

## Output format
Run ID / Model-data revisions / Hardware / Precision-kernel / Token batch / Schedule / Pilot evidence / Checkpoint / Unknown.

See [mixed precision hardware](references/mixed-precision-hardware.md) for the detailed checklist and source notes.
