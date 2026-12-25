---
name: environment-reproducibility
description: "Captures runtime, system, package, accelerator, driver, and data versions so results can be recreated. Use when installing dependencies, running tests or training, or comparing results across machines."
metadata:
  version: "1.0.0"
---

# Environment Reproducibility

## When to use / when not to use
**Use when:** Behavior or results depend on runtime, dependency, GPU, driver, or data environment.
**Do not use when:** The change is independent of execution environment and no reproducibility claim is made.

## Inputs
- Runtime versions and OS/architecture.
- Dependency lockfiles and package manager.
- GPU, driver, CUDA/ROCm, data and tokenizer versions when relevant.

## Procedure
1. Inspect declared runtime and lockfile before installing anything.
2. Record actual versions from the running environment, not only desired versions.
3. Pin direct dependencies and resolve transitive dependencies using the repository's package manager.
4. Run a clean install or reproducibility check in CI/container and record hardware/software identity.

## Evidence required
Runtime version output, lockfile, system/GPU inventory, resolved package list, command log, and seed.

## Pitfalls
Recording requested versions instead of installed versions; omitted CUDA driver; mutable branch dependencies; untracked dataset changes.

## Verification
A clean environment can recreate the package set and run the documented smoke test.

## Output format
Environment / Versions / Lockfiles / Hardware / Data identity / Reproduction command / Result.
