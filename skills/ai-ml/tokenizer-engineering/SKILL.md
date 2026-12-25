---
name: tokenizer-engineering
description: "Designs and validates tokenizer vocabulary, normalization, special tokens, fertility, and serialization compatibility. Use when training or changing a tokenizer for a language model."
metadata:
  version: "1.0.0"
---

# Tokenizer Engineering

## When to use / when not to use
**Use when:** A tokenizer is being trained, resized, replaced, or evaluated for a target corpus.
**Do not use when:** The tokenizer is fixed and the task only needs to encode existing training examples.

## Inputs
- Training corpus snapshot and license status.
- Target languages/domains and target vocabulary size.
- Required BOS/EOS/PAD/chat special-token contract.

## Procedure
1. Freeze the corpus snapshot and normalization before tokenizer training.
2. Compare candidate algorithms or vocab sizes using the same sample and training budget.
3. Measure fertility, byte coverage, unknown/byte fallback, encode-decode round trips, and special-token isolation.
4. Persist tokenizer files, added-token IDs, normalization config, and exact version with every dataset/model artifact.

## Evidence required
Corpus hash, tokenizer training config, vocabulary, fertility report, round-trip tests, and saved artifact hashes.

## Pitfalls
Changing tokenizer after training starts; special-token collision; testing only English; mismatched tokenizer and model vocab dimensions.

## Verification
Round-trip and special-token tests pass, target-language fertility is measured, and model/data use the identical tokenizer revision.

## Output format
Corpus / Algorithm / Vocab / Special tokens / Fertility / Coverage / Tests / Artifact revision.
