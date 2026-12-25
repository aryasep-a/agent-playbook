---
name: corpus-cleaning
description: "Cleans raw text corpora by removing markup, boilerplate, corruption, spam, and unsuitable documents while preserving provenance. Use when preparing web, book, code, or multilingual text for tokenizer training or pretraining."
metadata:
  version: "1.0.0"
---

# Corpus Cleaning

## When to use / when not to use
**Use when:** Raw text sources need normalization, quality filtering, language identification, or document-level rejection.
**Do not use when:** The task is model evaluation and data must remain untouched for contamination checks.

## Inputs
- Raw source files and source metadata.
- Language/domain targets and minimum document rules.
- Cleaning version, normalization policy, and audit sample plan.

## Procedure
1. Profile source distributions before modifying data.
2. Apply deterministic decoding, markup/boilerplate removal, whitespace and Unicode normalization, and document quality filters.
3. Run language identification and retain confidence/source metadata; do not infer language from filename alone.
4. Sample rejected and retained records by source, then compare distributions and keep raw-to-clean lineage.

## Evidence required
Before/after counts, rejection reasons, cleaner version, sampled records, language scores, and source lineage.

## Pitfalls
Overcleaning minority languages; stripping code/math structure; dropping provenance; nondeterministic filters with changing models.

## Verification
The output is reproducible, source traceability remains intact, and manual samples confirm intended content retention.

## Output format
Source inventory / Cleaning rules / Rejection counts / Language mix / Samples / Output hash.

See [corpus cleaning checklist](references/corpus-cleaning-checklist.md) for the detailed checklist and source notes.
