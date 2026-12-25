---
name: tensor-shape-reasoning
description: "Tracks tensor dimensions, layouts, broadcasting, attention heads, and loss shapes through a model. Use when implementing transformer blocks, attention, batching, or debugging dimension errors."
metadata:
  version: "1.0.0"
---

# Tensor Shape Reasoning

## When to use / when not to use
**Use when:** A tensor operation or architecture change risks shape mismatch or unintended broadcasting.
**Do not use when:** The issue is unrelated to tensor data or numerical operations.

## Inputs
- Batch, sequence, hidden, head, and vocabulary dimensions.
- Input/output tensor shapes and dtypes per layer.
- Masking and layout conventions.

## Procedure
1. Write symbolic dimensions before code: B, T, H, n_heads, n_kv_heads, D_head.
2. Annotate each projection, reshape, transpose, and merge with its expected shape.
3. Check divisibility and broadcasting rules explicitly; include GQA/MQA head mapping.
4. Add small deterministic tensor tests using non-square dimensions to expose accidental equality assumptions.

## Evidence required
Shape trace, assertions, minimal tensor test output, and parameter dimensions.

## Pitfalls
Assuming square matrices; silent broadcasting; forgetting contiguous/layout constraints; masking on wrong axis.

## Verification
Forward and backward pass succeed on small asymmetric shapes and match an independent reference calculation.

## Output format
Symbol table / Shape trace / Invariants / Test inputs / Result / Unknowns.
