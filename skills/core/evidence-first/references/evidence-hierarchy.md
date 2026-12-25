# Evidence hierarchy

Prefer the evidence closest to the underlying truth. This order is a default, not a substitute for domain judgment:

1. Local executable evidence: tests, logs, benchmark samples, file and line references, commit identity.
2. Official documentation matching the installed version.
3. Maintainer source code, release notes, and changelogs.
4. Original papers, official author repositories, and primary datasets.
5. A reproducible independent measurement.
6. Blogs, forums, and other AI answers are discovery leads, not final proof.

For a code claim, record the runtime and dependency versions. For numeric claims, record a script and units. For legal claims, cite the actual license or regulation text. For benchmark claims, retain raw samples and controlled conditions.

Required claim shape:

```text
Claim: ...
Evidence: file:line / command output / official source + version
Confidence: high | medium | low
Unknown: what was not established
```

Do not hide contradictions. Narrow a claim to what the evidence supports and mark assumptions explicitly.
