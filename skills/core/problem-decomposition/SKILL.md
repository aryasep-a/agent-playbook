---
name: problem-decomposition
description: "Turns ambiguous or large work into testable work units with dependencies and acceptance conditions. Use when a request spans multiple subsystems, phases, or unknowns."
metadata:
  version: "1.0.0"
---

# Problem Decomposition

## When to use / when not to use
**Use when:** The task is broad, cross-cutting, blocked by unknowns, or likely to create a large uncontrolled diff.
**Do not use when:** The request is a single bounded change with an obvious verification step.

## Inputs
- User outcome and scope boundaries.
- Known system components and constraints.
- Risks, dependencies, and unresolved questions.

## Procedure
1. State the desired outcome and non-goals in one paragraph.
2. Split by independently verifiable responsibility, not by arbitrary file count.
3. Order work by dependency and risk; identify the first uncertainty-reducing experiment.
4. Give each unit an acceptance check and explicit stop condition.

## Evidence required
Task graph, repository map, constraints, reproducible unknowns, and acceptance checks.

## Pitfalls
Breaking work into vague verbs; overlooking cross-cutting dependencies; starting parallel tasks with shared mutable state.

## Verification
Every work unit has an observable result, owner/agent, dependency, and bounded acceptance criterion.

## Output format
Outcome / Non-goals / Work units / Dependencies / Risks / Acceptance checks.
