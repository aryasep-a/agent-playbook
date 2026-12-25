---
name: checkpoint-resume
description: "Saves and restores complete training state so interrupted jobs continue without silent optimizer, scheduler, RNG, or data-position drift. Use when checkpointing, preempting, migrating, or recovering a training run."
metadata:
  version: "1.0.0"
---

# Checkpoint and Resume

## When to use / when not to use
**Use when:** Training must resume after interruption, resource expiry, failure, or machine change.
**Do not use when:** Only a final inference weights export is required.

## Inputs
- Model, optimizer, scheduler, scaler, step, and RNG state.
- Sampler/data cursor, tokens_seen, config, tokenizer, dataset revision, and software versions.
- Checkpoint storage path and retention constraints.

## Procedure
1. Define a versioned checkpoint schema and write to a temporary path before atomic promotion.
2. Save model and optimizer state, scheduler/scaler, step, RNG state per rank where needed, sampler position, tokens_seen, config, and data/tokenizer identity.
3. Validate checksums and schema on load; reject incompatible/missing training state instead of initializing defaults silently.
4. Resume a short run and compare next-batch identity and next-step behavior with an uninterrupted control.

## Evidence required
Checkpoint manifest, hashes, source revision, config, resume log, and deterministic continuation test.

## Pitfalls
Saving weights only; non-atomic partial writes; omitting random or sampler state; loading with a changed tokenizer; resetting counters silently.

## Verification
A forced interruption/resume test reproduces the expected next sample and continues with monotonic step/token counters.

## Output format
Checkpoint ID / Schema / Saved state / Data cursor / Integrity / Resume compatibility / Verification.
