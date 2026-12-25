---
name: limited-gpu-runbook
description: "Plans short, quota-aware GPU sessions with cheap sanity gates, checkpoint cadence, and resume-ready artifacts. Use when access to accelerators is temporary, shared, preemptible, or strictly budgeted."
metadata:
  version: "1.0.0"
---

# Limited GPU Runbook

## When to use / when not to use
**Use when:** GPU time, quota, credits, or machine availability is limited or interruptible.
**Do not use when:** CPU-only development or an always-on dedicated training cluster is available.

## Inputs
- Available GPU model, VRAM, quota, and session expiry.
- Current checkpoint and next experiment objective.
- Expected setup time, training speed, and artifact storage.

## Procedure
1. Preflight environment and data before opening the scarce GPU window.
2. Run the smallest correctness and memory test before the target experiment.
3. Estimate tokens per second, checkpoint duration, and safe stop margin from a measured pilot.
4. Save a verified checkpoint and logs before session expiry; upload only artifacts needed for recovery.

## Evidence required
GPU/session identity, measured pilot speed, checkpoint hash, resume manifest, quota usage, and stop timestamp.

## Pitfalls
Burning the window compiling unverified dependencies; running without a checkpoint; estimating speed from another GPU; failing to leave stop margin.

## Verification
The session has a validated target, bounded spend, verified checkpoint, and documented next resume action.

## Output format
Session / Hardware / Objective / Pilot / Budget / Stop margin / Checkpoint / Resume command.
