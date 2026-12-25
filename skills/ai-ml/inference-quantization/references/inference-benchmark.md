# Inference and quantization benchmark

## Workload matrix
Benchmark prompt lengths and generated lengths separately. Include low and high concurrency, warm and cold starts, and context lengths near the deployment limit.

## Report separately
- Prefill: prompt tokens/s and time-to-first-token.
- Decode: generated tokens/s and inter-token latency percentiles.
- Memory: weights, KV cache, workspace, allocated and reserved peak.
- Quality: perplexity where meaningful, task metrics, and fixed-prompt paired comparisons.

## Quantization record
Record source checkpoint revision, tokenizer, calibration dataset/version, quantizer version, bit format, group size, activation precision, scales/zero-points, runtime/kernel, and output checksum. GGUF, AWQ, GPTQ, and FP8 represent different packaging/quantization paths; do not infer compatibility or quality from a format label.

## Decision rule
Choose the lowest-cost configuration that passes the predeclared quality, latency, throughput, and memory thresholds. Include at least one repeat and preserve raw benchmark samples.
