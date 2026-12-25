---
name: technical-writing-documentation
description: "Produces accurate technical documentation from verified implementation and operational evidence. Use when writing READMEs, API docs, ADRs, changelogs, model cards, runbooks, or migration guides."
metadata:
  version: "1.0.0"
---

# Technical Writing and Documentation

## When to use / when not to use
Use when a change affects installation, configuration, operation, integration, or evaluation. Do not document unverified behavior.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Identify reader and task.
2. Inspect interfaces and execute examples.
3. Organize around install, configure, use, troubleshoot, upgrade, and reference.
4. Keep examples minimal, safe, copyable, and credential-free.
5. Link authoritative sources and distinguish supported behavior from assumptions.
6. Recheck commands, links, versions, outputs after final code change.

## Evidence required
Source references, executed examples, link check, version info, reviewer checklist.

## Pitfalls
README drift; undocumented defaults; destructive copy-paste commands; invented benchmarks; stale links.

## Verification
Clean reader completes documented happy path and understands common recovery path.

## Output format
Audience / Task / Prerequisites / Steps / Expected result / Troubleshooting / Version.
