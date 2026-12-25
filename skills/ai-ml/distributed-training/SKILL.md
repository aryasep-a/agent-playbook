---
name: distributed-training
description: "Implements and verifies single-node multi-GPU PyTorch DDP with deterministic sharding, gradient accumulation, and globally correct token accounting. Use when splitting model replicas across GPUs or debugging distributed training steps."
metadata:
  version: "1.0.0"
---

# Distributed Training Basics

## When to use / when not to use
**Use when:** Training runs on more than one GPU with replicated model parameters and synchronized gradients.
**Do not use when:** A single GPU run is sufficient or model/pipeline/tensor parallelism is the actual requirement.

## Inputs
- World size, rank/local rank, backend, and launch command.
- Dataset size, sampler/shard rule, seed, and drop_last policy.
- Microbatch, accumulation steps, sequence length, and token counter semantics.

## Procedure
1. Use one process per GPU and bind each process to its local device; initialize and tear down the process group reliably.
2. Shard data deterministically by rank/epoch/seed; call sampler.set_epoch(epoch) when using DistributedSampler and avoid duplicate samples across ranks unless policy allows it.
3. For accumulation, place both forward and backward inside model.no_sync() for non-final microbatches; synchronize on the final microbatch.
4. Normalize loss/gradients according to the actual global token denominator; count tokens_seen as per-rank tokens × world_size only when each rank processes an equal non-overlapping token count.
5. Test one-GPU versus two-GPU equivalence on a tiny deterministic dataset, then verify no duplicate/missing sample IDs and synchronized parameters.

## Evidence required
Launch command, rank logs, sampler indices, world size, token accounting, gradient-sync test, and parameter checksums.

## Pitfalls
Putting backward outside no_sync; double-counting padded samples; identical data on every rank; omitting world_size from global tokens; assuming DDP shards input automatically; hanging collectives on asymmetric control flow.

## Verification
All ranks process the intended disjoint samples, sync occurs on the final accumulation step, counters match the shard audit, and ranks end with identical parameters.

## Output format
Topology / Sharding / Seed / Accumulation / Sync boundary / Global tokens / Equivalence result / Failure behavior.

See [ddp invariants](references/ddp-invariants.md) for the detailed checklist and source notes.
