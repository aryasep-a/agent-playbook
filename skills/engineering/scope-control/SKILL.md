---
name: scope-control
description: "Keeps implementation aligned with the requested outcome and prevents unrelated refactors, speculative files, or feature creep. Use when a task is broad, an agent finds adjacent issues, or the diff begins expanding."
metadata:
  version: "1.0.0"
---

# Scope Control

## When to use / when not to use
**Use when:** The patch risks exceeding the requested scope or introduces optional cleanup.
**Do not use when:** The user explicitly requests a broad redesign or multi-area audit.

## Inputs
- Original user request and non-goals.
- Proposed file list and acceptance criteria.
- Adjacent findings and their direct relevance.

## Procedure
1. Map every planned edit to an explicit requirement or necessary enabling change.
2. Keep unrelated defects in a separate note or follow-up plan.
3. Avoid unrequested dependencies, frameworks, sample apps, or generated assets.
4. Recheck changed-file count and diff intent before commit.

## Evidence required
Requirement-to-file mapping, diff summary, and explicit list of deferred adjacent findings.

## Pitfalls
Treating 'nice to have' as required; rewriting neighboring modules; auto-formatting unrelated files.

## Verification
Every changed file is justified, no unrelated behavior changed, and deferred work is recorded outside the implementation diff.

## Output format
In scope / Out of scope / Necessary enabling edits / Deferred findings / Diff audit.
