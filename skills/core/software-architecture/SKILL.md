---
name: software-architecture
description: "Defines maintainable module boundaries, dependency direction, data flow, and architectural trade-offs. Use when designing a subsystem, splitting a monolith, or changing cross-module responsibilities."
metadata:
  version: "1.0.0"
---

# Software Architecture

## When to use / when not to use
Use for decisions affecting multiple modules, deployment units, or long-lived contracts. Avoid architecture docs for trivial edits.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Map current boundaries and data/control flow.
2. Identify reliability, latency, security, cost, testability, and evolvability requirements.
3. Compare at least two designs including simplest baseline.
4. Define responsibilities, dependency direction, data ownership, and failure boundaries.
5. Record an ADR and validate the riskiest assumption with a spike.

## Evidence required
System context, component/data-flow diagram, ADR, interface contracts, spike/test results.

## Pitfalls
Premature microservices; circular dependencies; shared mutable state; hypothetical scale; unclear migration ownership.

## Verification
Dependencies follow intended direction, each component has clear responsibility, failure handling is explicit.

## Output format
Context / Constraints / Options / Decision / Boundaries / Data flow / Failure modes / Migration.
