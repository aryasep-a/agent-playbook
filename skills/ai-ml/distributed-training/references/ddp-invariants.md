# DDP invariants

PyTorch DistributedDataParallel synchronizes gradients; it does not shard input batches automatically. The caller must supply deterministic non-overlapping data shards, commonly through DistributedSampler. Call `sampler.set_epoch(epoch)` when epoch-dependent shuffling is used. Record seed, world size, sampler length, padding/drop policy, and sample IDs per rank.

For gradient accumulation, include both forward and backward inside `ddp_model.no_sync()` on all non-final microbatches. The final microbatch executes outside the context and triggers synchronization.

Global token accounting must use actual valid tokens. Multiplying per-rank token count by `world_size` is valid only when all ranks process equal non-overlapping valid-token counts. Padding, uneven final batches, or duplicated samples need explicit accounting.

Smoke-test single- and multi-rank behavior on a tiny deterministic dataset; assert that rank shards satisfy the selected coverage policy, synchronized parameters match, and a global token counter is correct.

Primary reference: https://docs.pytorch.org/docs/stable/generated/torch.nn.parallel.DistributedDataParallel.html
