#!/usr/bin/env python3
"""Estimate decoder-only parameter count and memory terms; not a profiler."""
from __future__ import annotations
import argparse
import json
import math

DTYPE_BYTES = {"fp32": 4.0, "fp16": 2.0, "bf16": 2.0, "int8": 1.0, "int4": 0.5}
GIB = 1024 ** 3


def estimate(args: argparse.Namespace) -> dict[str, object]:
    if args.hidden % args.heads:
        raise ValueError("hidden size must be divisible by attention heads")
    if not 1 <= args.kv_heads <= args.heads:
        raise ValueError("kv-heads must be between 1 and heads")
    if min(args.vocab, args.hidden, args.layers, args.intermediate, args.heads,
           args.batch, args.seq, args.world_size) <= 0:
        raise ValueError("all model and workload dimensions must be positive")
    if args.ce_chunk_rows < 0:
        raise ValueError("ce-chunk-rows cannot be negative")
    if not math.isfinite(args.activation_factor) or args.activation_factor < 0:
        raise ValueError("activation-factor must be finite and non-negative")
    head_dim = args.hidden // args.heads
    kv_dim = args.kv_heads * head_dim
    token_embedding = args.vocab * args.hidden
    attention = args.hidden * args.hidden * 2 + args.hidden * kv_dim * 2
    mlp = 3 * args.hidden * args.intermediate
    norms = 2 * args.hidden
    per_layer = attention + mlp + norms
    final_norm = args.hidden
    output_head = 0 if args.tied_embeddings else args.vocab * args.hidden
    total = token_embedding + args.layers * per_layer + final_norm + output_head

    weight_bytes = DTYPE_BYTES[args.dtype]
    grad_bytes = 0.0 if args.inference else 4.0 if args.grad_dtype == "fp32" else weight_bytes
    optimizer_bytes = 0.0 if args.inference else (8.0 if args.optimizer == "adam" else 4.0 if args.optimizer == "sgd-momentum" else 0.0)
    master_bytes = 0.0 if args.inference or not args.master_weights else 4.0
    weights, gradients = total * weight_bytes, total * grad_bytes
    optimizer, master = total * optimizer_bytes, total * master_bytes
    activation = 0.0 if args.inference else args.batch * args.seq * args.hidden * args.layers * weight_bytes * args.activation_factor
    logits_dtype_bytes = 4.0 if args.fp32_logits else weight_bytes
    logits_rows = args.batch * args.seq
    full_logits = logits_rows * args.vocab * logits_dtype_bytes
    effective_chunk_rows = min(logits_rows, args.ce_chunk_rows) if args.ce_chunk_rows and not args.inference else logits_rows
    chunked_logits = effective_chunk_rows * args.vocab * logits_dtype_bytes
    # A positive chunk size models the largest logits tile retained at once.
    logits = chunked_logits if args.ce_chunk_rows else full_logits
    kv_cache = 2 * args.layers * args.batch * args.seq * args.kv_heads * head_dim * weight_bytes
    training_total = 0.0 if args.inference else weights + gradients + optimizer + master + activation + logits
    inference_total = weights + full_logits + kv_cache if args.inference else 0.0
    return {
        "parameters": int(total),
        "parameter_breakdown": {
            "token_embedding": int(token_embedding), "attention_per_layer": int(attention),
            "mlp_per_layer": int(mlp), "norms_per_layer": int(norms),
            "all_layers": int(args.layers * per_layer), "final_norm": int(final_norm),
            "output_head": int(output_head), "tied_embeddings": bool(args.tied_embeddings),
        },
        "memory_bytes_per_rank": {
            "weights": int(weights), "gradients": int(gradients),
            "optimizer_states": int(optimizer), "master_weights": int(master),
            "activation_heuristic": int(activation), "logits": int(logits),
            "full_logits_reference": int(full_logits), "chunked_logits_peak": int(chunked_logits),
            "logits_rows": int(logits_rows), "effective_ce_chunk_rows": int(effective_chunk_rows),
            "training_total_estimate": int(training_total), "inference_total_estimate": int(inference_total),
            "kv_cache_inference": int(kv_cache),
        },
        "memory_gib_per_rank": {
            key: round(value / GIB, 9) for key, value in {
                "weights": weights, "gradients": gradients, "optimizer_states": optimizer,
                "master_weights": master, "activation_heuristic": activation, "logits": logits,
                "full_logits_reference": full_logits, "chunked_logits_peak": chunked_logits,
                "training_total_estimate": training_total, "inference_total_estimate": inference_total,
                "kv_cache_inference": kv_cache,
            }.items()
        },
        "assumptions": {
            "dtype": args.dtype, "grad_dtype": args.grad_dtype, "optimizer": args.optimizer,
            "activation_factor": args.activation_factor, "batch_is_per_rank": True,
            "world_size": args.world_size,
            "ddp_note": "DDP replicates model state; this estimate is per rank and is not divided by world_size.",
            "ce_chunk_rows": args.ce_chunk_rows,
            "ce_note": "Chunking applies to training cross-entropy logits only and bounds the retained logits tile; it does not model every kernel workspace or prove a particular fused CE implementation.",
            "parameter_formula": "bias-free decoder-only block, no learned positional embeddings, two norm scales per layer, final norm, SwiGLU MLP; adapt for other architectures",
            "excludes": ["allocator fragmentation", "kernel workspaces", "communication buffers", "implementation-specific temporary tensors"],
        },
    }


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--vocab", type=int, required=True)
    p.add_argument("--hidden", type=int, required=True)
    p.add_argument("--layers", type=int, required=True)
    p.add_argument("--intermediate", type=int, required=True)
    p.add_argument("--heads", type=int, required=True)
    p.add_argument("--kv-heads", type=int, default=None)
    p.add_argument("--batch", type=int, default=1, help="per-rank batch")
    p.add_argument("--seq", type=int, default=2048)
    p.add_argument("--dtype", choices=DTYPE_BYTES, default="bf16")
    p.add_argument("--grad-dtype", choices=("model", "fp32"), default="fp32")
    p.add_argument("--optimizer", choices=("adam", "sgd-momentum", "none"), default="adam")
    p.add_argument("--master-weights", action="store_true")
    p.add_argument("--fp32-logits", action="store_true")
    p.add_argument("--ce-chunk-rows", type=int, default=0, help="maximum logits rows resident for chunked CE; 0 models full logits")
    p.add_argument("--tied-embeddings", action="store_true")
    p.add_argument("--inference", action="store_true")
    p.add_argument("--activation-factor", type=float, default=2.0)
    p.add_argument("--world-size", type=int, default=1)
    return p


if __name__ == "__main__":
    parser = build_parser()
    ns = parser.parse_args()
    if ns.kv_heads is None:
        ns.kv_heads = ns.heads
    if not math.isfinite(ns.activation_factor) or ns.activation_factor < 0 or ns.ce_chunk_rows < 0:
        parser.error("activation-factor must be finite and non-negative; ce-chunk-rows cannot be negative")
    try:
        print(json.dumps(estimate(ns), indent=2, sort_keys=True))
    except ValueError as exc:
        parser.error(str(exc))
