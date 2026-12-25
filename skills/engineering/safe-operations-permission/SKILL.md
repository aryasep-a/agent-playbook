---
name: safe-operations-permission
description: "Classifies tool and terminal actions by reversibility, privilege, cost, and blast radius before execution. Use when deleting, overwriting, publishing, spending compute, changing permissions, or modifying production resources."
metadata:
  version: "1.0.0"
---

# Safe Operations and Permission

## When to use / when not to use
**Use when:** An action is destructive, external-facing, costly, privileged, irreversible, or can expose data.
**Do not use when:** The action is read-only and has no meaningful side effect.

## Inputs
- Exact target and scope of operation.
- Expected side effect, reversibility, and recovery plan.
- Authorization and applicable policy.

## Procedure
1. Inspect the exact target and current state before acting.
2. Classify as read-only, reversible, destructive, costly, or external publication.
3. Require explicit authorization for high-impact actions; use dry-run or staging first.
4. Create a backup or rollback plan, execute the narrowest operation, and verify the post-state.

## Evidence required
Target identity, authorization, dry-run output, backup/rollback reference, command, and post-operation state.

## Pitfalls
Assuming permissions from connector presence; deleting by wildcard; leaking secrets in logs; publishing unreviewed artifacts.

## Verification
The operation stays within authorized scope and recovery is tested or the non-reversibility is disclosed.

## Output format
Action / Target / Risk class / Authorization / Preview / Recovery / Execution / Verification.
