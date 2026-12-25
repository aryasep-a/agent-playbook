# Benchmark protocol

Record hardware model and topology, driver/runtime, framework and package versions, model/data revision, seed, workload, dtype, batch size, context length, concurrency, and power/clock constraints if available.

Warm up the exact code path. Synchronize asynchronous accelerators before timing. Capture multiple independent samples and report median plus spread; use p50/p95/p99 for latency where meaningful. Keep compile time, startup, prefill, decode, and steady-state throughput distinct. Compare equal output quality and decoding settings. Retain raw samples and script. A single best run is not a benchmark.
