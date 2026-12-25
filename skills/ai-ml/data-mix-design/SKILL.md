---
name: data-mix-design
description: "Designs weighted training-data mixtures across sources, domains, languages, and quality tiers. Use when choosing sampling weights, temperature sampling, upsampling, or curriculum stages."
metadata:
  version: "1.0.0"
---

# Data Mix Design

## When to use / when not to use
Use when combining corpora or changing source weights. Not for one fixed source.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Build a source table with provenance, license, token counts, language/domain, quality, and contamination risk.
2. Define target distribution and slice constraints.
3. Calculate effective sampling probabilities and repeated exposure.
4. Cap tiny sources that would be oversampled.
5. Freeze manifest and seed; log realized token counts.
6. Run ablations before promoting a mix.

## Evidence required
Dataset manifest hashes, formula/weights, realized token counts, seed, ablation metrics, license evidence.

## Pitfalls
Confusing document share with token share; oversampling tiny corpora; hidden cross-source duplicates; weights not summing to one.

## Verification
Probabilities sum to one, realized proportions meet tolerance, each source maps to a versioned manifest.

## Output format
Target / Source table / Sampling rule / Weights / Expected tokens / Realized mix / Ablations / Risks.
