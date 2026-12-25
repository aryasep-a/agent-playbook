---
name: git-workflow
description: "Manages branches, commits, diffs, reviews, and merges with clean history and recoverable changes. Use when editing a repository, preparing a PR, resolving conflicts, or shipping a fix."
metadata:
  version: "1.0.0"
---

# Git Workflow

## When to use / when not to use
**Use when:** Any change needs to be recorded, reviewed, shared, or merged in Git.
**Do not use when:** The user asks only for analysis and explicitly prohibits repository changes.

## Inputs
- Current branch and working-tree state.
- Base revision and intended change boundary.
- Branch protection and merge policy, if discoverable.

## Procedure
1. Inspect status, branch, recent commits, and existing uncommitted work before editing.
2. Use a descriptive task branch where the repository has a base history; do not overwrite unrelated changes.
3. Keep commits logically scoped and verify the final diff against the base.
4. Open PR with evidence, inspect CI and review findings, then merge only under the stated policy.

## Evidence required
Branch name, commit SHA, clean diff, PR URL, review state, and CI run status.

## Pitfalls
Committing user changes without consent; force-push without recovery; merging before CI; committing secrets or generated caches.

## Verification
Working tree and diff are understood, commit history is auditable, and merge state is confirmed from GitHub.

## Output format
Base / Branch / Commits / Diff / PR / CI / Merge result / Recovery path.
