---
name: evidence-first
description: "Builds an auditable evidence trail for important technical claims, code changes, measurements, and data decisions. Use when a task needs proof, a factual assertion, or a completion claim."
metadata:
  version: "1.0.0"
---

# Evidence First

## When to use / when not to use
**Use when:** A claim affects implementation, acceptance, risk, cost, correctness, or the user's decision.
**Do not use when:** The task is purely creative and makes no factual or operational claims.

## Inputs
- Claim under review and the decision it affects.
- Relevant files, logs, test output, versions, and source links.
- Known constraints and what is not yet observable.

## Procedure
1. Translate each important statement into a falsifiable claim.
2. Choose the closest evidence: execution output, exact source lines, versioned official docs, source code, paper, or reproducible measurement.
3. Record provenance, timestamp/version, environment, and limitations next to the claim.
4. Keep unsupported statements in Unknown; do not upgrade inference into fact.

## Evidence required
Command output, file:line, commit SHA, source URL plus version/date, dataset identifier, or reproducible calculation artifact.

## Pitfalls
Treating a search snippet as proof; citing docs for a different installed version; confusing correlation with causation; omitting negative results.

## Verification
A reviewer can reproduce or independently inspect every material claim; unsupported items remain explicitly unknown.

## Output format
Claim / Evidence / Confidence / Unknown, followed by the decision enabled by that evidence.

See [evidence hierarchy](references/evidence-hierarchy.md) for the detailed checklist and source notes.
