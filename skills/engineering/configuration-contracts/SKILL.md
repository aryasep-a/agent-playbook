---
name: configuration-contracts
description: "Defines strict config schemas, CLI precedence, defaults, and fail-fast validation without silent fallback. Use when adding training flags, loading YAML/JSON configs, or wiring environment variables and command-line options."
metadata:
  version: "1.0.0"
---

# Configuration and CLI Contracts

## When to use / when not to use
**Use when:** Configuration, CLI, environment variables, or runtime defaults control behavior, especially training and evaluation.
**Do not use when:** A one-off local experiment has no persisted or user-facing configuration contract.

## Inputs
- Actual config file and sample invocation.
- Schema, supported keys, defaults, and precedence rules.
- Existing entry point and config loading code.

## Procedure
1. Define one canonical schema and reject unknown or missing required keys.
2. Specify precedence explicitly, for example CLI > environment > config > documented default; do not rely on incidental parser order.
3. Tests must load the real committed config through the production loader, not only a dummy dict or mocked namespace.
4. Fail closed on invalid values, unavailable acceleration, unknown config keys, and unsupported modes; never silently switch model, dtype, attention kernel, or dataset path.
5. Print a redacted resolved-config summary and record its hash in run metadata.

## Evidence required
Schema, real-config integration test, CLI invocation, resolved-config output, and failure-case test results.

## Pitfalls
Accepting unknown keys; config test bypasses loader; truthy string booleans; silent fallback to CPU/FP32/SDPA; secret values in logs.

## Verification
Changing a real config key changes the resolved runtime behavior, invalid keys fail non-zero, and no unsupported mode silently degrades.

## Output format
Config schema / Precedence / Invocation / Resolved values / Rejected values / Test output / Risks.

See [config contracts](references/config-contracts.md) for the detailed checklist and source notes.
