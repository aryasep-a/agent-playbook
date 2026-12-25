---
name: transformer-architecture
description: "Designs decoder-only transformer components, causal attention, embeddings, GQA/MQA, RoPE, RMSNorm, SwiGLU, residuals, and initialization. Use when building or reviewing a transformer model architecture."
metadata:
  version: "1.0.0"
---

# Transformer Architecture

## When to use / when not to use
**Use when:** The model architecture, layer structure, attention, positional encoding, or parameter tying is being implemented or changed.
**Do not use when:** The task only trains or evaluates an already fixed architecture.

## Inputs
- Architecture specification and target parameter/context budget.
- Hidden size, layers, query/KV heads, intermediate size, vocab, and norm/activation choices.
- Tensor shapes, parameter-count target, and supported hardware kernels.

## Procedure
1. Write a parameterized architecture table before coding, including dimensions and residual paths.
2. Specify causal-mask semantics, RoPE positions, GQA head mapping, and tied/untied output embeddings.
3. Check normalization/activation placement and initialization against the chosen source paper or official reference implementation.
4. Implement one block with shape tests and compare logits/gradients against a small trusted reference.

## Evidence required
Architecture table, source paper/repo, shape tests, parameter breakdown, and numerical comparison.

## Pitfalls
Borrowing a variant without noting deviations; incorrect causal mask; head_dim mismatch; RoPE position offset errors; unintended untied embeddings.

## Verification
The model passes shape, causality, small-batch overfit, parameter-count, and serialization round-trip checks.

## Output format
Architecture / Dimensions / Component choices / Deviations / Tests / Parameter target / Hardware constraints.
