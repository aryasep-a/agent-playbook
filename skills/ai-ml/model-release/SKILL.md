---
name: model-release
description: "Publishes reproducible model artifacts with model cards, licenses, provenance, evaluation, and hub repository hygiene. Use when releasing checkpoints or maintaining public model repositories."
metadata:
  version: "1.0.0"
---

# Model Release and Hub Operations

## When to use / when not to use
Use before publishing or updating a model repository. Do not publish weights before license, rights, security, and integrity checks.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Audit base-model and dataset licenses and attribution.
2. Verify checkpoint, tokenizer, config, generation config, and shard checksums.
3. Remove secrets, personal identifiers, machine-specific paths, and sensitive logs.
4. Prepare model card with intended use, limitations, architecture, data summary, compute, evaluation, safety notes, and citations.
5. Test clean download/load and smoke inference.
6. Publish immutable revision; label quantized derivatives with source revision and recipe.

## Evidence required
License texts, provenance manifest, checksums, model card, clean-load test, evaluation report, published revision URL.

## Pitfalls
Assuming base license permits redistribution; uploading optimizer states/secrets; moving tags; unlabeled quantized derivatives.

## Verification
Clean environment downloads exact revision, verifies checksums, loads model, and runs documented smoke inference.

## Output format
Release / Source revisions / License / Artifacts / Checksums / Model card / Evaluation / Smoke test / Limitations.

See [Hugging Face Hub release operations](references/huggingface-hub-release.md) for safe CLI examples and verification steps.
