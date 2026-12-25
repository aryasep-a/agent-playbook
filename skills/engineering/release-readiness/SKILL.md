---
name: release-readiness
description: "Determines whether software/model releases meet quality, security, compatibility, documentation, and rollback gates. Use when preparing tags, publishing artifacts, production deployments, or version announcements."
metadata:
  version: "1.0.0"
---

# Release Readiness

## When to use / when not to use
Use before public or production releases. Do not tag while mandatory checks are pending or failed.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Freeze scope and map requirements to evidence.
2. Run lint, type checks, tests, packaging/install smoke tests, security/license checks.
3. Verify docs, examples, changelog, versions, checksums.
4. Audit diff for secrets, private data, placeholders, dead files, generated junk.
5. Confirm CI green on exact candidate commit and platform matrix.
6. Tag only after gates; retain rollback artifacts.

## Evidence required
Exact commit SHA, CI run, test output, diff audit, artifact hashes, changelog, rollback plan.

## Pitfalls
Tagging moving branch; skipped tests reported as passed; unpinned deps; missing migration notes; announce before artifacts exist.

## Verification
Tag points to verified commit and clean install/use smoke test passes from published artifact.

## Output format
Version / Commit / Gates / CI / Artifacts / Compatibility / Rollback / Decision.
