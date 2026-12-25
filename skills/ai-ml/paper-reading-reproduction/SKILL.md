---
name: paper-reading-reproduction
description: "Extracts ML paper claims, methods, assumptions, and reproducible protocols, then checks author code. Use when evaluating research or reproducing a reported model result."
metadata:
  version: "1.0.0"
---

# Paper Reading and Reproduction

## When to use / when not to use
Use when a paper informs architecture, training, benchmark, or reproduction decisions. Not for casual background reading.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Read method, experiment setup, limitations, appendices, and baselines.
2. Convert the target figure/table into a measurable claim.
3. Record model, tokenizer, data, preprocessing, optimizer, schedule, token budget, seeds, hardware, precision, and evaluation.
4. Inspect official code at an immutable revision and map paper settings to implementation.
5. Reproduce the smallest informative result first; log deviations and variance.

## Evidence required
Paper revision, official code commit, config, data provenance, environment, raw metrics, seeds, and deviations.

## Pitfalls
Treating code defaults as paper settings; comparing different tokenizers/splits; citing one noisy run; silently using a later revision.

## Verification
Report distinguishes exact reproduction, partial reproduction, and conceptual replication.

## Output format
Target claim / Paper settings / Code mapping / Deviations / Protocol / Results / Confidence / Unknowns.
