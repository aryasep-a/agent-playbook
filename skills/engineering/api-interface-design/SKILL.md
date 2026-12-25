---
name: api-interface-design
description: "Designs stable APIs with explicit schemas, error semantics, versioning, and compatibility rules. Use when creating or changing REST, RPC, CLI, library, or service boundaries."
metadata:
  version: "1.0.0"
---

# API and Interface Design

## When to use / when not to use
Use whenever another module, service, user, or automation depends on an interface. Not for throwaway local helpers.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Define consumers and resource/command boundaries.
2. Specify types, required/optional fields, defaults, validation, and unknown-field policy.
3. Define errors, retryability, idempotency, pagination, and timeouts.
4. Set compatibility/deprecation policy.
5. Add examples and contract tests for success, invalid input, and failure.
6. Review auth, rate limits, and data exposure.

## Evidence required
Schema/spec, examples, contract tests, compatibility notes, security review.

## Pitfalls
Ambiguous null vs omitted; leaking internal exceptions; non-idempotent retries; silent default changes; inconsistent pagination.

## Verification
Consumer can implement without reading internals and contract tests enforce behavior.

## Output format
Consumers / Contract / Validation / Errors / Idempotency / Versioning / Examples / Tests.
