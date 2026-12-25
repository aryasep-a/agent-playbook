---
name: dataset-versioning
description: "Versions datasets as immutable reproducible artifacts with manifests, checksums, lineage, and split boundaries. Use when creating, transforming, publishing, or reusing training/evaluation data."
metadata:
  version: "1.0.0"
---

# Dataset Versioning

## When to use / when not to use
Use whenever data changes can alter training, evaluation, or release claims.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Keep source snapshots immutable with revision/date/checksum.
2. Version dataset and schema separately.
3. Record ordered transformations, code commit, parameters, tokenizer revision, and seeds.
4. Keep train/validation/test boundaries explicit and record split hashes.
5. Validate schema, counts, token counts, EOS packing, and samples.
6. Publish manifest and checksums; never overwrite a version.

## Evidence required
Manifest, checksums, source/license lineage, transformation commit, split hashes, validation report, artifact location.

## Pitfalls
Mutable URLs; changing tokenizer without version bump; using test data in filtering; overwriting aliases without immutable revisions.

## Verification
A clean consumer can verify checksums and reconstruct transformations.

## Output format
Dataset ID/version / Sources / Schema / Transform graph / Splits / Checksums / Validation / License.
