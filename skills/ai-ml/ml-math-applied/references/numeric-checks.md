# Applied ML numeric checks

## Dimensional analysis
- Matrix product: [B, T, H] × [H, V] → [B, T, V].
- Mean token loss divides by the number of unmasked target tokens, not necessarily batch × sequence.
- Global tokens per optimizer update = per-rank microbatch × sequence × accumulation × world size, assuming every rank processes equal full microbatches.

## Training FLOPs
The 6ND rule is a first-order dense-transformer approximation: approximately 6 FLOPs per parameter per training token for forward plus backward. It omits architecture-specific attention overhead, activation recomputation, optimizer updates, communication, and padding. Use measured throughput for wall-clock estimates.

## Memory units
- FP32 = 4 bytes/element; BF16/FP16 = 2; INT8 = 1; nominal INT4 = 0.5 before scales/metadata.
- GiB = bytes / 2^30; GB = bytes / 10^9.
- KV cache = 2 × layers × batch × context × KV heads × head dimension × bytes per element.

## Numerical stability
Use FP32 accumulation for sensitive reductions, normalization statistics, and cross-entropy where the implementation requires it. FP16 commonly needs GradScaler; BF16 usually has a wider exponent range and typically does not. Confirm actual kernel behavior and hardware support rather than assuming dtype names guarantee it.
