---
name: security-engineering
description: "Threat-models software changes and applies controls for input validation, authentication, authorization, dependencies, and data handling. Use when exposing endpoints or handling sensitive/untrusted data."
metadata:
  version: "1.0.0"
---

# Security Engineering

## When to use / when not to use
Use when a feature crosses trust boundaries or handles secrets, user data, files, models, or external commands.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Identify assets, entry points, privileged operations, and attacker capabilities.
2. Threat-model spoofing, tampering, repudiation, disclosure, denial of service, and privilege escalation.
3. Validate untrusted inputs; use parameterized queries and safe subprocess argument arrays.
4. Enforce least privilege and bounded resource use.
5. Review dependencies, secrets, logs, uploads, serialization, and supply chain.
6. Add negative tests.

## Evidence required
Threat model, dependency/advisory review, security tests, permissions, remediation record.

## Pitfalls
Client-only validation; shell interpolation; broad cloud credentials; unsafe pickle; private repo treated as secret store.

## Verification
High-risk threats have mitigations and regression tests; residual risks are documented.

## Output format
Assets / Boundaries / Threats / Controls / Tests / Findings / Residual risk.
