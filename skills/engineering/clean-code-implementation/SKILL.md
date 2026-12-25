---
name: clean-code-implementation
description: "Implements a bounded change using existing language and repository conventions, clear interfaces, and minimal maintainable code. Use when adding features, fixing defects, or writing production scripts."
metadata:
  version: "1.0.0"
---

# Clean Code Implementation

## When to use / when not to use
**Use when:** A verified requirement needs code changes.
**Do not use when:** A design decision is still unresolved or a patch is not yet justified by a reproduced failure.

## Inputs
- Acceptance criteria and codebase map.
- Local style, supported language version, and dependency policy.
- Tests and neighboring implementation examples.

## Procedure
1. Choose the narrowest module and preserve existing public contracts unless change is required.
2. Keep functions cohesive, types explicit, and error paths visible.
3. Avoid unnecessary abstractions, hidden global state, magic constants, and silent defaults.
4. Add focused tests and update docs when behavior or configuration changes.

## Evidence required
Diff, tests, static checks, relevant code references, and documented behavior changes.

## Pitfalls
Overengineering; broad cleanup mixed into feature diff; swallowing errors; coding around an unknown instead of documenting it.

## Verification
The patch meets acceptance criteria, follows local patterns, and passes targeted tests plus required quality gates.

## Output format
Change summary / Design boundary / Files changed / Tests / Trade-offs / Risks.
