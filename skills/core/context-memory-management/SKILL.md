---
name: context-memory-management
description: "Manages agent context, durable notes, handoffs, and retrieval boundaries to reduce token waste without losing decisions. Use for work spanning sessions, large repositories, experiments, or multiple agents."
metadata:
  version: "1.0.0"
---

# Context and Memory Management

## When to use / when not to use
Use for long-running work with decisions/evidence that must survive context changes. Never store secrets or unnecessary personal data.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Separate durable facts, temporary observations, assumptions, and unknowns.
2. Store only decisions, constraints, evidence pointers, identifiers, and next steps.
3. Keep concise index linking to detailed artifacts.
4. Preserve provenance and timestamps for mutable facts.
5. Handoff current commit/artifact, completed checks, blockers, and exact next action.
6. Do not copy credentials or personal data.

## Evidence required
Decision log, source pointers, timestamp/version, handoff checklist, retrieval test.

## Pitfalls
Treating model memory as source of truth; verbose transcripts; stale facts; storing credentials; missing next action.

## Verification
Fresh agent resumes without guessing state or repeating completed work.

## Output format
Goal / Current state / Decisions / Evidence / Assumptions / Unknowns / Next action.
