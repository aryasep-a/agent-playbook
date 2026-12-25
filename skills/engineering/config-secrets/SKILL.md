---
name: config-secrets
description: "Separates application configuration from credentials and enforces safe secret injection, rotation, and redaction. Use when adding environment variables, API keys, tokens, config files, or deployment secrets."
metadata:
  version: "1.0.0"
---

# Configuration and Secrets

## When to use / when not to use
Use whenever configuration contains credentials or controls deployment behavior. Never store secrets in source, sample configs, logs, or tests.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Classify values as public config, sensitive config, or secret.
2. Load secrets from environment or approved manager; validate at startup.
3. Keep examples credential-free.
4. Redact values in logs, traces, diagnostics, and resolved-config summaries.
5. Restrict scope and permissions; rotate exposed credentials.
6. Test missing values fail clearly and secrets never appear in logs.

## Evidence required
Config schema, secret source, access policy, redaction tests, rotation/revocation procedure.

## Pitfalls
Committing .env; printing request headers; production credentials in CI; assuming base64 is encryption.

## Verification
Secret scan passes, missing values fail closed, captured logs contain no secret fixtures.

## Output format
Keys / Classification / Injection / Permissions / Redaction / Rotation / Tests / Risk.
