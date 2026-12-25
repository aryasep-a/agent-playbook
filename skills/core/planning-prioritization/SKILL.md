---
name: planning-prioritization
description: "Orders work by impact, failure risk, dependencies, and verification cost, then sets a bounded execution sequence. Use when creating a plan, choosing next steps, or reducing scope under resource limits."
metadata:
  version: "1.0.0"
---

# Planning and Prioritization

## When to use / when not to use
**Use when:** There are multiple tasks competing for limited time, compute, budget, or review capacity.
**Do not use when:** Only one mandatory step exists and no sequencing decision is needed.

## Inputs
- Goal and deadline or resource budget.
- Task list with dependencies and impact.
- Known blockers and critical-path constraints.

## Procedure
1. Identify the critical path and tasks that reduce major uncertainty.
2. Prioritize correctness, safety, data rights, and reproducibility gates before expensive runs.
3. Defer nice-to-have polish until the smallest end-to-end path works.
4. Set checkpoints, stop conditions, and a plan for the next limited resource window.

## Evidence required
Prioritized backlog with dependency rationale, resource budget, and measurable exit criteria.

## Pitfalls
Prioritizing visible polish over correctness; ignoring dependencies; planning more work than available context or compute.

## Verification
The first action is clear, expensive work has a gate, and deferred items are named rather than silently dropped.

## Output format
Objective / Priority order / Rationale / Dependencies / Budget / Stop conditions.
