# Corpus cleaning checklist

- Preserve immutable raw source snapshots, license metadata, and document IDs.
- Normalize decoding, Unicode, and whitespace deterministically; record each transformation.
- Remove markup and boilerplate only with rules tested on source-specific samples.
- Flag spam, repetition, corruption, language mismatch, and short/empty documents with explicit reason codes.
- Sample accepted and rejected documents by source, language, and domain.
- Compare distributions before/after cleaning to detect systematic loss of minority or specialist content.
- Store cleaner version, config, source hashes, output hashes, and audit results.
