---
name: source-research
description: "Finds and ranks primary sources for APIs, versions, licenses, papers, benchmarks, and domain facts. Use when researching a dependency, framework behavior, scientific claim, or current specification."
metadata:
  version: "1.0.0"
---

# Source Research

## When to use / when not to use
**Use when:** A task asks what is supported, current, licensed, documented, or reported by a primary source.
**Do not use when:** The question can be answered solely by inspecting the supplied repository or executing a local test.

## Inputs
- Precise question and the claim to verify.
- Technology/product name and exact installed or target version.
- Jurisdiction, date range, or hardware target when relevant.

## Procedure
1. Search the official specification, vendor docs, maintainer repository, release notes, paper, or legal text first.
2. Open the source and check relevant sections, version labels, publication dates, and deprecation notes.
3. Cross-check high-impact or ambiguous claims with a second primary source or executable reproduction.
4. Use community posts only to discover failure modes or leads; do not cite them as final authority.

## Evidence required
Direct official URL, version or commit, exact section/line, publication date where relevant, plus corroborating execution if available.

## Pitfalls
Searching broad keywords without version constraints; quoting snippets; citing a secondary summary over its underlying source.

## Verification
Each factual conclusion traces to an opened primary source and is scoped to the version/date actually checked.

## Output format
Question / Primary sources / Findings / Conflicts / Confidence / Unknown.

See [primary source map](references/primary-source-map.md) for the detailed checklist and source notes.
