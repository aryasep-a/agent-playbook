# Mixed precision and hardware gates

## Precision choice

- Prefer BF16 autocast when the accelerator supports BF16 and the model/runtime path has been tested. BF16 has a wider exponent range than FP16, but support is hardware- and kernel-dependent.
- On hardware without BF16 support, FP16 autocast generally needs dynamic gradient scaling (`GradScaler`) to reduce gradient underflow. Call `scaler.unscale_(optimizer)` before gradient clipping, then use `scaler.step(optimizer)` and `scaler.update()`.
- Keep normalization statistics/accumulation and cross-entropy/log-sum-exp reduction in FP32 where the implementation allows explicit control. A safe explicit logits-loss path is `cross_entropy(logits.float(), targets)`; verify loss and gradients against a full-FP32 reference on small tensors.
- Chunked cross-entropy is an option when materializing `[batch, sequence, vocab]` logits in FP32 exceeds VRAM. Chunk over sequence or vocabulary without changing the reduction denominator; validate equivalence of loss and gradients against a full reference on small tensors before relying on the chunked implementation.

## Attention compatibility

Upstream FlashAttention-2 CUDA support lists Ampere, Ada, and Hopper; BF16 also requires those architectures. Older NVIDIA GPUs such as Turing should not be assumed to support that FA2 CUDA path. Select an explicitly supported alternative (for example, PyTorch SDPA) and test it on the actual device. Never swallow a kernel import/runtime error and silently label the run as FlashAttention.

## Required preflight

Record GPU model and compute capability, driver, CUDA/ROCm, framework build, attention backend, dtype, and tested batch/context shape. Fail loudly when a requested precision or kernel is unsupported, unless an explicit fallback policy is configured and logged.

## Primary references

- PyTorch AMP: https://docs.pytorch.org/docs/stable/amp.html
- AMP examples: https://docs.pytorch.org/docs/stable/notes/amp_examples.html
- FlashAttention upstream requirements: https://github.com/Dao-AILab/flash-attention
