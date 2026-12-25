---
name: codebase-understanding
description: "Maps repository structure, entry points, data flow, tests, configuration, and conventions before editing. Use when entering an unfamiliar repo, auditing code, or locating the right change boundary."
metadata:
  version: "1.0.0"
---

# Codebase Understanding

## When to use / when not to use
**Use when:** The task requires changing, debugging, or reviewing an existing repository.
**Do not use when:** The user explicitly asks for a standalone prototype with no existing repo context.

## Inputs
- Repository root and requested outcome.
- Build/test commands and runtime metadata.
- Relevant paths, entry points, and recent history when available.

## Procedure
1. List the tree and identify manifests, entry points, tests, CI, docs, and generated files.
2. Trace the target behavior from interface to implementation and data/config boundary.
3. Read neighboring conventions and recent relevant commits before choosing an edit point.
4. Summarize ownership boundaries, constraints, and unknowns; do not change files during initial mapping.

## Evidence required
Repository tree, file:line references, package/runtime metadata, test commands, and relevant commit history.

## Pitfalls
Reading only README; assuming folder names describe behavior; editing before discovering generated code or interfaces.

## Verification
A second engineer can locate the implementation path and explain which tests protect it.

## Output format
Repo map / Entrypoints / Data flow / Contracts / Tests / Constraints / Unknowns.
