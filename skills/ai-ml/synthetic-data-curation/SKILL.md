---
name: synthetic-data-curation
description: "Generates and curates synthetic training examples with provenance, diversity controls, quality review, and contamination safeguards. Use when creating model-generated SFT, preference, or evaluation data."
metadata:
  version: "1.0.0"
---

# Synthetic Data Curation

## When to use / when not to use
Use when generated examples supplement a dataset. Never treat synthetic output as ground truth without independent validation.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Define coverage matrix and acceptance rubric before generation.
2. Record generator revision, prompt version, decoding settings, and timestamp.
3. Generate bounded batches; retain raw outputs and failures.
4. Validate structure, factuality, policy, diversity, and near-duplicates.
5. Use independent models or human review for high-impact claims.
6. Deduplicate against train and protected evaluation sets.
7. Report rubric agreement and error rates.

## Evidence required
Prompt/model revisions, generation IDs, schema validation, dedup report, review labels, acceptance statistics.

## Pitfalls
Self-reinforcing errors; stylistic collapse; benchmark leakage; unversioned prompt changes; synthetic examples overwhelming real data.

## Verification
Held-out audit sample meets predeclared quality threshold and traces to generation settings.

## Output format
Objective / Coverage / Generator / Prompt / Filters / Review / Contamination / Accepted version / Risks.
