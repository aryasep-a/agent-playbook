---
name: license-source-compliance
description: "Audits license, attribution, provenance, and redistribution constraints for code, datasets, models, and derived artifacts. Use when importing dependencies or publishing software, data, checkpoints, or derived models."
metadata:
  version: "1.0.0"
---

# License and Source Compliance

## When to use / when not to use
Use before adding external assets or releasing derived artifacts. Public availability does not imply permission.

## Inputs
- Goal, constraints, and relevant artifacts.
- Current system/data state and versioned sources.
- Acceptance criteria and resource limits.

## Procedure
1. Locate authoritative license/terms at exact source revision.
2. Record holder, SPDX identifier, attribution, notice, patent, copyleft, and redistribution clauses.
3. For datasets/models inspect source terms, model terms, data restrictions, and acceptable-use rules separately.
4. Trace derivative artifacts.
5. Escalate ambiguity and quarantine unapproved material.

## Evidence required
License text URL/hash, source revision, attribution, dependency inventory, written decision.

## Pitfalls
Assuming model weights share code license; ignoring dataset terms; trusting badges; treating absent license as permissive.

## Verification
Every released external component has a permission basis and required notices.

## Output format
Artifact / Source / Revision / License / Obligations / Intended use / Decision / Unknowns.
