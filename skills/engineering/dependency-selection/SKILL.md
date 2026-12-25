---
name: dependency-selection
description: "Evaluates packages and tools using maintenance, license, compatibility, security, API stability, footprint, and exit cost. Use when adding or replacing a library, runtime, or service."
metadata:
  version: "1.0.0"
---

# Dependency Selection

## When to use / when not to use
**Use when:** A new external dependency or managed service is proposed.
**Do not use when:** The task can be completed with an existing dependency or standard library and no selection decision is needed.

## Inputs
- Required capability and target environment.
- Candidate list including existing stack and no-dependency baseline.
- License, version, release cadence, security, and maintenance evidence.

## Procedure
1. Compare at least one alternative and the no-new-library option.
2. Inspect official docs, source, license, release history, supported runtimes, and known vulnerabilities.
3. Run a minimal compatibility and performance spike when runtime behavior matters.
4. Record lockfile changes, transitive footprint, migration path, and removal cost before adoption.

## Evidence required
License text, official docs, release/commit history, advisory results, lockfile diff, and reproducible spike.

## Pitfalls
Choosing by stars alone; unpinned versions; overlooking transitive licenses or platform wheels; treating benchmark claims as measurements.

## Verification
The selected dependency is compatible, licensed, maintained enough for the risk, and reproducibly installed.

## Output format
Need / Candidates / Baseline / Evidence / Choice / Risks / Pinning / Exit plan.
