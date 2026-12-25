---
name: parameter-memory-calculation
description: "Calculates model parameters, weights, gradients, optimizer states, activations, logits, and KV cache from model dimensions. Use when sizing model memory, selecting context length, or checking a VRAM budget."
metadata:
  version: "1.0.0"
---

# Parameter and Memory Calculation

## When to use / when not to use
**Use when:** A model-size or VRAM decision depends on parameter count, training states, logits, or inference cache.
**Do not use when:** Actual peak memory must be profiled; a static estimate is being mistaken for a measurement.

## Inputs
- Vocabulary, hidden size, layers, intermediate size, heads, and KV heads.
- Batch, sequence length, dtype bytes, optimizer, and tied embedding choice.
- Activation-checkpointing or implementation assumptions.

## Procedure
1. Compute parameter components from actual projection dimensions, including output head tying.
2. Estimate weights, gradients, optimizer moments, optional master weights, and a separate activation heuristic.
3. Compute logits as batch × sequence × vocabulary × element bytes and KV cache as 2 × layers × batch × sequence × KV heads × head dimension × bytes.
4. Run scripts/estimate_llm.py and compare with an empty-run and peak-memory profile on target hardware.

## Evidence required
Calculator command/output, model dimensions, dtype/optimizer assumptions, and measured peak allocation if available.

## Pitfalls
Double-counting tied embeddings; omitting optimizer state; assuming DDP divides model memory; treating activation heuristic as exact; forgetting vocab-sized logits.

## Verification
Known parameter-count cases pass and each memory category is reported separately with uncertainty boundaries.

## Output format
Architecture inputs / Parameter breakdown / Training memory / Logits / KV cache / Measured delta / Unknown.

See [memory accounting](references/memory-accounting.md) for the detailed checklist and source notes.

Run the [LLM memory calculator](../../../scripts/estimate_llm.py) for deterministic parameter, logits, and KV-cache estimates.
