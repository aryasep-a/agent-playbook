---
name: benchmark-methodology
description: "Designs fair, repeatable performance comparisons with controlled hardware, software, warmup, seeds, and statistical summaries. Use when measuring throughput, latency, memory, model quality, or competing implementations."
metadata:
  version: "1.0.0"
---

# Benchmark Methodology

## When to use / when not to use
**Use when:** Numbers will be used to compare models, kernels, libraries, or system configurations.
**Do not use when:** The task only needs a rough capacity estimate rather than a measured result.

## Inputs
- Metric and measurement boundary.
- Hardware, software versions, workload, seed, and concurrency.
- Warmup, repetition count, and baseline implementation.

## Procedure
1. Fix the workload and all environment variables that affect the result.
2. Warm up, synchronize correctly, and collect multiple independent runs.
3. Report median and spread (and tail percentiles for latency) rather than the best run.
4. Compare identical quality settings and disclose failures, cache state, and measurement overhead.

## Evidence required
Raw samples, benchmark script, environment manifest, seed, repetitions, and statistical summary.

## Pitfalls
Single-run claims; comparing different batch sizes or precision; timing asynchronous GPU calls without synchronization.

## Verification
Another run on the stated environment can reproduce the method and reach a statistically comparable range.

## Output format
Question / Setup / Workload / Samples / Summary / Quality parity / Limitations.

See [benchmark protocol](references/benchmark-protocol.md) for the detailed checklist and source notes.
