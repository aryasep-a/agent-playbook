---
name: inference-quantization
description: "Optimizes LLM inference and quantization while measuring prefill, decode, KV-cache memory, latency, and quality. Use when deploying or benchmarking BF16, FP16, INT8, INT4, GGUF, AWQ, GPTQ, or FP8 models."
metadata:
  version: "1.0.0"
---

# Inference and Quantization

## When to use / when not to use
Use when reducing inference memory/cost or improving serving throughput. Do not select formats from file size alone.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Separate prefill and decode; measure TTFT, inter-token latency, throughput, concurrency.
2. Estimate KV cache as 2*layers*batch*context*kv_heads*head_dim*bytes.
3. Compare baseline with GGUF/AWQ/GPTQ/FP8 using compatible kernels.
4. Measure peak allocated/reserved memory and workspace.
5. Evaluate perplexity and task quality on fixed prompts, including long context.
6. Record calibration data, recipe, group size, runtime, and artifact hash.

## Evidence required
Artifact hashes, runtime/kernel versions, hardware, workload, memory telemetry, latency distributions, throughput, quality deltas.

## Pitfalls
Prefill-only comparison; ignoring concurrent KV cache; unsupported FP8 kernels; treating formats as interchangeable; changing prompts or sampling.

## Verification
Repeatable benchmark covers prefill/decode, memory is plausible, quality loss stays within declared budget.

## Output format
Baseline / Runtime / Format / Calibration / Workload / Memory / Prefill / Decode / Quality / Decision.
See [inference benchmark](references/inference-benchmark.md) for workload matrices, metrics, quantization metadata, and decision rules.
