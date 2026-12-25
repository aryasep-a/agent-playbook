---
name: dedup-quality-filter
description: "Builds auditable corpus deduplication, quality filtering, and privacy triage with transactional storage. Use when cleaning pretraining or SFT corpora before packing or release."
metadata:
  version: "1.0.0"
---

# Deduplication and Quality Filtering

## When to use / when not to use
Use before corpus mixing, packing, or publishing. Never destructively filter the only raw copy.

## Inputs
- Immutable raw snapshot and source/license metadata.
- Exact/near-duplicate policy, language/domain rules, and PII risk threshold.
- Output schema and audit retention policy.

## Procedure
1. Preserve raw inputs; assign stable IDs and content hashes.
2. Run exact dedup with ${HERMES_SKILL_DIR}/scripts/sqlite_dedup.py; the bundled script uses explicit transactions and rollback.
3. Apply normalized near-dedup and quality filters as separate labeled stages; retain rejection reason and source ID.
4. Run PII triage with ${HERMES_SKILL_DIR}/scripts/pii_scan.py; review positives and known benign false positives.
5. Sample retained/rejected records by source, language, length, and score. Measure precision/recall on labeled fixtures.
6. Write a new immutable dataset version; never mutate the raw snapshot.

## Evidence required
Raw/output hashes, dedup counts, transaction logs, thresholds, labeled precision/recall sample, PII review, provenance.

## Pitfalls
Committing partial SQLite batches; removing rare languages; treating regex matches as proof; retaining PII in logs; treating an IP address or version string as an email/phone match.

## Verification
Reruns are idempotent, injected failures roll back, positive and benign false-positive fixtures are tested, and every exclusion has a reason.

## Output format
Snapshot / Transformations / Counts / Thresholds / PII findings / Manual review / Output version / Known misses.
Bundled executables: `${HERMES_SKILL_DIR}/scripts/sqlite_dedup.py` ([source](scripts/sqlite_dedup.py)) and `${HERMES_SKILL_DIR}/scripts/pii_scan.py` ([source](scripts/pii_scan.py)).
