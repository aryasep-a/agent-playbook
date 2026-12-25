---
name: dataset-license-audit
description: "Audits dataset provenance, license terms, restrictions, attribution, consent, and redistribution rights before use. Use when collecting corpora, mixing public datasets, or publishing model weights or data."
metadata:
  version: "1.0.0"
---

# Dataset License Audit

## When to use / when not to use
**Use when:** A dataset or corpus is about to be downloaded, transformed, trained on, shared, or redistributed.
**Do not use when:** The data is synthetic and generated wholly within the project with no external source material.

## Inputs
- Dataset source and exact version/snapshot.
- License and terms of service as published by the rights holder.
- Intended uses: training, evaluation, redistribution, commercial use, and release.

## Procedure
1. Trace every dataset to the original publisher or authoritative repository.
2. Read the actual license and dataset terms; distinguish code, data, model, and content licenses.
3. Record attribution, non-commercial/no-redistribution clauses, privacy/consent restrictions, and jurisdictional issues.
4. Quarantine unclear or incompatible sources until reviewed; do not infer permission from public accessibility.

## Evidence required
Original license text, dataset card or source page, snapshot/hash, download date, and a documented rights decision.

## Pitfalls
Assuming public means unrestricted; relying on a mirror's license; ignoring terms that govern derived data or trained models.

## Verification
Every included source has traceable provenance and a permitted use decision for the actual release plan.

## Output format
Dataset / Source / Snapshot / License / Allowed uses / Restrictions / Decision / Unknown.
