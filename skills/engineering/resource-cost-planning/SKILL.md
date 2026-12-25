---
name: resource-cost-planning
description: "Estimates compute, storage, bandwidth, latency, and monetary cost with explicit assumptions and safety margins. Use when planning model training, evaluation, inference, or cloud infrastructure."
metadata:
  version: "1.0.0"
---

# Resource and Cost Planning

## When to use / when not to use
Use before committing compute spend or constrained hardware. Do not treat peak vendor throughput as measured runtime.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Separate setup, training, evaluation, storage, and serving costs.
2. Delegate token/FLOPs calculations to scaling-compute-estimation and memory calculations to parameter-memory-calculation; those skills carry the portable bundled scripts.
3. Do not assume repository-root scripts are installed alongside this skill.
4. Replace peak throughput with measured end-to-end throughput and include checkpoint/eval downtime.
5. Model optimistic/base/pessimistic scenarios with margin.
6. Set alerts and stop conditions.

## Evidence required
Calculator inputs/output, hardware/pricing source, measured throughput, scenario assumptions, stop threshold.

## Pitfalls
Ignoring data loading/checkpoint time; confusing aggregate FLOPs with per-rank memory; excluding KV cache; ignoring egress/storage.

## Verification
Pilot updates estimates, budget has hard stop, every cost number has units and source date.

## Output format
Workload / Hardware / Memory / Compute / Runtime / Cost scenarios / Margin / Stop.
