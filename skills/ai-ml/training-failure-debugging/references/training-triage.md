# Training triage

Before restarting, preserve the failing step, last known-good checkpoint, exact batch/sample IDs, resolved config, RNG/sampler state, and device telemetry. Classify the failure into numerical instability, data corruption, shape/mask error, unsupported kernel/dtype, memory pressure, distributed synchronization, or I/O.

Use a fixed batch to test finite inputs, activations, logits, loss, gradients, and optimizer updates. Change one variable per experiment. For OOM, record allocated/reserved peak memory and distinguish logits/activations/workspace from model state. For throughput drops, profile input pipeline, communication, kernels, and synchronization rather than changing batch size blindly.
