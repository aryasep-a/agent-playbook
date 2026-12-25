# Dataset integrity and packing invariants

## Packing

Define whether EOS is included at every source-document end, how empty documents are handled, and whether the final shard must end with EOS. Every packed boundary must be traceable to a source document. The checker requires `document_token_lengths` (one positive token count per source document, excluding EOS) alongside `input_ids`; this makes each separator position verifiable instead of guessing boundaries from the packed stream. Do not allow one document's final tokens to run into the next without the separator policy being met. Store source IDs and shard hashes.

## SQLite deduplication

Use a stable content hash with a UNIQUE constraint. Wrap a batch in an explicit transaction (for example `BEGIN IMMEDIATE`); commit only after inserts and counters complete. On any exception, roll back the whole batch. Make retry behavior idempotent and test it with fault injection. Do not rely on implicit autocommit for a multi-step operation.

## Evaluation contamination

Run exact-match and n-gram overlap checks from training data to held-out eval data. Report match counts, normalization, n-gram size, and candidate snippets/IDs. Common phrases and templates can create false positives; overlap is a review signal, not proof of leakage. Keep train/eval split boundaries immutable.

## PII filters

Test positive examples for every detector and negative/benign examples such as dates, IP addresses, software versions, and model identifiers. Measure false positives on stratified samples. A regex hit is not proof of personal data; quarantine for review according to policy rather than silently deleting uncertain records.


## Primary references

- SQLite transaction control (`BEGIN`, `COMMIT`, `ROLLBACK`, `IMMEDIATE`): https://www.sqlite.org/lang_transaction.html
- SQLite atomic commit model: https://www.sqlite.org/atomiccommit.html
