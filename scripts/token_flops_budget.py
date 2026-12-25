#!/usr/bin/env python3
"""Compute optimizer-step token budget and first-order dense transformer training FLOPs."""
from __future__ import annotations
import argparse
import json
import math


def calculate(args: argparse.Namespace) -> dict[str, int | float | None]:
    values = (args.parameters, args.steps, args.microbatch, args.sequence, args.accumulation, args.world_size)
    if any(v <= 0 for v in values):
        raise ValueError("parameters, steps, microbatch, sequence, accumulation, and world-size must be positive")
    if not math.isfinite(args.measured_flops_per_second) or args.measured_flops_per_second < 0:
        raise ValueError("measured FLOPs per second must be finite and non-negative")
    tokens_per_step = args.microbatch * args.sequence * args.accumulation * args.world_size
    tokens_seen = tokens_per_step * args.steps
    flops = 6 * args.parameters * tokens_seen
    result: dict[str, int | float | None] = {
        "tokens_per_optimizer_step": tokens_per_step,
        "tokens_seen": tokens_seen,
        "training_flops_6nd": flops,
        "training_exaflops_6nd": flops / 1e18,
        "steps_for_target_tokens": math.ceil(args.target_tokens / tokens_per_step) if args.target_tokens else None,
        "seconds_at_measured_flops_per_second": flops / args.measured_flops_per_second if args.measured_flops_per_second else None,
    }
    return result


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--parameters", type=int, required=True, help="N model parameters")
    p.add_argument("--steps", type=int, required=True)
    p.add_argument("--microbatch", type=int, required=True, help="per rank")
    p.add_argument("--sequence", type=int, required=True)
    p.add_argument("--accumulation", type=int, default=1)
    p.add_argument("--world-size", type=int, default=1)
    p.add_argument("--target-tokens", type=int, default=0)
    p.add_argument("--measured-flops-per-second", type=float, default=0.0)
    args = p.parse_args()
    if args.target_tokens < 0 or not math.isfinite(args.measured_flops_per_second) or args.measured_flops_per_second < 0:
        p.error("target-tokens cannot be negative and measured-flops-per-second must be finite and non-negative")
    try:
        print(json.dumps(calculate(args), indent=2, sort_keys=True))
    except ValueError as exc:
        p.error(str(exc))

if __name__ == "__main__":
    main()
