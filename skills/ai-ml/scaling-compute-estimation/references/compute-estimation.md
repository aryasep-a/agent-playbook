# Compute estimation notes

For dense autoregressive transformer pretraining, `FLOPs ≈ 6 × N × D` is a useful first-order approximation, where N is parameter count and D is the number of training tokens. It is not an exact accounting for every architecture, attention implementation, optimizer, or recomputation policy. State what is excluded.

Global tokens per optimizer step:

`microbatch_per_rank × sequence_length × accumulation_steps × world_size`

If the final batch is partial, or ranks have unequal valid-token counts, count actual non-padding tokens rather than multiplying nominal sizes.

Keep theoretical FLOPs/s distinct from measured token/s. Use a short hardware-specific pilot for runtime estimates.
