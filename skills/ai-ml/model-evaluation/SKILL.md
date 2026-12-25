---
name: model-evaluation
description: "Evaluates language models with fixed validation data, generation prompts, contamination controls, rubric-based human checks, and regression tests. Use when selecting, debugging, or releasing a checkpoint after pretraining, SFT, or alignment."
metadata:
  version: "1.0.0"
---

# Model Evaluation

## When to use / when not to use
**Use when:** A model checkpoint must be compared, selected, debugged, or released.
**Do not use when:** The task is only to estimate training compute or inspect source code.

## Inputs
- Immutable model/tokenizer revisions and evaluation config.
- Train/validation/test split provenance and contamination policy.
- Metrics, prompts, decoding settings, and human rubric.

## Procedure
1. Freeze model, tokenizer, prompts, decode settings, datasets, and evaluator version.
2. Report validation loss/perplexity with tokenization and masking details.
3. Run fixed generation/eval sets across relevant languages and domains; include negative, refusal, and format-following checks where applicable.
4. Run ${HERMES_SKILL_DIR}/scripts/ngram_contamination.py on immutable train/eval extracts, then review candidate matches. Check exact and n-gram overlap against training data; treat overlap as review signal, not automatic proof of contamination.
5. Repeat stochastic evaluations with seeds and include confidence intervals or sample counts.

## Evidence required
Revision hashes, datasets, prompt set, evaluator code, decoding settings, raw outputs, metric tables, contamination report, and rubric records.

## Pitfalls
Comparing different tokenizers or decode params; test leakage; unreported prompt cherry-picking; interpreting a single metric as general intelligence.

## Verification
A clean rerun produces comparable results; every metric has a clear denominator and limitations; release gates are met.

## Output format
Model / Evaluator / Data / Settings / Metrics / Contamination / Human review / Regression / Limitations.

See [model evaluation protocol](references/model-evaluation-protocol.md) for the detailed checklist and source notes.
Bundled executable: `${HERMES_SKILL_DIR}/scripts/ngram_contamination.py` ([source](scripts/ngram_contamination.py)).
