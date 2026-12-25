---
name: sft-pipeline
description: "Builds supervised chat fine-tuning pipelines with templates, role boundaries, loss masking, packing, LoRA, QLoRA, and PEFT. Use when preparing instruction/chat data or tuning a pretrained model."
metadata:
  version: "1.0.0"
---

# Supervised Fine-Tuning Pipeline

## When to use / when not to use
Use for instruction tuning, conversational tuning, or domain adaptation. Not for raw continued pretraining.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Validate roles, turn ordering, tool calls, end markers, and malformed conversations.
2. Apply actual tokenizer chat template and inspect rendered tokens.
3. Construct labels explicitly: mask system/user/context when response-only loss is intended; retain assistant targets and correct end markers.
4. Test truncation, packing, multi-turn, and empty-target cases.
5. Choose full tuning, LoRA, or QLoRA based on budget and compatibility.
6. Record target modules, rank/alpha/dropout, quantization, and merge policy.
7. Evaluate base vs tuned on held-out slices.

## Evidence required
Rendered chat examples, token/label masks, template revision, PEFT config, resolved config, trainable parameter count, evaluation.

## Pitfalls
Unmasked user prompts; template mismatch at inference; truncating assistant targets; merging adapters into incompatible quantized base.

## Verification
Tiny batch has expected labels by token position, intended parameters receive gradients, inference uses same template/tokenizer.

## Output format
Schema / Template / Masking / PEFT choice / Config / Tests / Evaluation / Export contract.
See [SFT data contract](references/sft-data-contract.md) for token/label fixtures and PEFT decision details.
