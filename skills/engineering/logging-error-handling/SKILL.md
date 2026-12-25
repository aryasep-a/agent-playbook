---
name: logging-error-handling
description: "Designs actionable structured logs and predictable errors with correlation IDs, severity, retries, and redaction. Use when instrumenting services, debugging production failures, or defining failure semantics."
metadata:
  version: "1.0.0"
---

# Logging and Error Handling

## When to use / when not to use
Use when code crosses process, network, storage, or user-facing boundaries. Do not suppress exceptions.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Define structured fields: timestamp, level, event, component, correlation ID, safe context.
2. Classify retryable/permanent/validation/cancellation errors.
3. Preserve causes in protected logs and return safe public messages.
4. Use bounded retries with backoff/jitter and idempotency.
5. Add error-rate, latency, saturation, and retry metrics.
6. Test redaction, timeout, retry, cancellation, propagation.

## Evidence required
Log schema, error taxonomy, retry policy, redaction tests, example events.

## Pitfalls
Retry storms; logging tokens or PII prompts; HTTP 200 for errors; broad catches that lose root cause.

## Verification
Simulated dependency failure produces correlated redacted event and expected caller-visible error.

## Output format
Boundary / Event schema / Error classes / Retry policy / Redaction / Metrics / Tests.
