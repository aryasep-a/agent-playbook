# SFT data and loss contract

## Canonical conversation
Keep a normalized internal schema with ordered messages, explicit role, content, and structured tool-call/result fields. Render only through the target tokenizer's chat template. Store tokenizer and template revision with the dataset manifest.

## Response-only loss masking
For each rendered token, define whether it is a target. System, developer, user, and context tokens are usually masked with the ignore index when training response-only SFT. Assistant response tokens and required end-of-turn markers remain targets. Tool-call supervision depends on the task and must be explicitly decided.

A tiny fixture should show token IDs and labels side by side, including:
- one user/assistant exchange;
- multiple assistant turns;
- tool call plus tool result;
- truncation at a boundary;
- packed examples with separators;
- an example whose assistant target becomes empty.

## PEFT decisions
LoRA updates selected modules with low-rank adapters. Record rank, alpha, dropout, target modules, and trainable parameter count. QLoRA adds a quantized frozen base and trainable adapters; record quantization type, compute dtype, and compatibility constraints. Full fine-tuning requires optimizer and gradient memory accounting. Adapter merge/export must be tested against the exact base revision.
