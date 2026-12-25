---
name: dataset-integrity-packing
description: "Validates deduplication, EOS-delimited sequence packing, shard boundaries, evaluation n-gram contamination, and PII filters. Use when building token shards, deduplicating corpora, or preparing leakage-safe evaluation sets."
metadata:
  version: "1.0.0"
---

# Dataset Integrity and Packing

## When to use / when not to use
**Use when:** Documents are deduplicated, packed into training shards, scanned for personal data, or compared against held-out evaluation text.
**Do not use when:** The task is model architecture or inference without data mutation.

## Inputs
- Document schema, token IDs, EOS ID, and packing policy.
- SQLite database/schema and transaction boundaries if deduplicating.
- Train/eval split identities, n-gram threshold, and PII policy.

## Procedure
1. Validate every packed document boundary: one EOS separates consecutive source documents, final EOS policy is explicit, and shards never silently truncate or concatenate across missing separators.
2. Use stable content hashes with a UNIQUE constraint; perform each dedup batch in an explicit transaction and commit only after all inserts and counters succeed.
3. Build exact and n-gram contamination checks against held-out evaluation data; report candidate overlaps for review and measure false positives.
4. Test PII detectors with positive examples and benign false-positive fixtures (dates, IPs, version strings, model identifiers); review sampled matches before removal.
5. Persist source IDs, split IDs, shard manifests, tokenizer/EOS revision, dropped-record reasons, and deterministic hashes.

## Evidence required
EOS boundary report, SQLite integrity/transaction tests, dedup counts, overlap pairs, PII positive/negative tests, and shard hashes.

## Pitfalls
EOS token collision or omission; partial DB writes after exceptions; near-duplicate overfiltering; n-gram common phrase false positives; removing benign IDs as PII; leakage through packing boundaries.

## Verification
Fault-injection rollback leaves no partial batch; repeated dedup is idempotent; known EOS corruption is caught; positive PII is found and false-positive fixtures stay clean.

## Output format
Source snapshot / Dedup rule / Packing invariant / Shards / Eval overlap / PII findings / Integrity tests / Unknown.

See [dataset integrity](references/dataset-integrity.md) for the detailed checklist and source notes.

Use the bundled [EOS shard validator](scripts/dataset_integrity.py) via ${HERMES_SKILL_DIR}/scripts/dataset_integrity.py. For corpus deduplication and PII triage, load dedup-quality-filter; for evaluation contamination, load model-evaluation. This keeps each portable script with its owning skill.
Bundled executable: `${HERMES_SKILL_DIR}/scripts/dataset_integrity.py` ([source](scripts/dataset_integrity.py)).
