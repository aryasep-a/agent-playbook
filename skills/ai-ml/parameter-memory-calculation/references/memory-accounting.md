# Memory accounting

Separate parameter weights, gradients, optimizer states, optional FP32 master weights, activations, temporary workspaces, logits, and KV cache. An optimizer-state estimate depends on the optimizer and implementation; do not assume every optimizer has Adam's two FP32 moments. DDP replicates model state on every rank; it does not shard parameters.

For a decoder with GQA, KV-cache bytes are approximately `2 × layers × batch × sequence × kv_heads × head_dim × bytes_per_element`. Full logits occupy `batch × sequence × vocab × bytes_per_element`; a FP32 loss path may use 4 bytes per logit even when model activations use FP16/BF16. Chunked cross-entropy can bound peak logits memory by processing vocabulary or sequence chunks, but its exact savings depend on the implementation.

Static estimates omit allocator fragmentation, kernel workspaces, activation recomputation, and implementation-specific buffers. Confirm with a peak-memory profile on the target GPU.
