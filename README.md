# Agent Playbook

A project-neutral operating system for engineering and AI/ML agents: inspect the repo, gather primary evidence, plan bounded changes, implement, test, debug, benchmark, and verify before claiming completion. This is a procedural skill pack, not a human curriculum or a project-specific prompt.

## Contents

- `CONSTITUTION.md` — mandatory rules, evidence hierarchy, safety, and completion contract.
- `skills/core/` — universal reasoning, evidence, QA, and verification procedures.
- `skills/engineering/` — repository, implementation, dependency, Git, environment, and configuration procedures.
- `skills/ai-ml/` — the AI/ML lifecycle, including model math, data integrity, architecture, training, evaluation, and DDP fundamentals.
- `scripts/` — deterministic validators, calculators, and data-integrity helpers.
- `tests/` and `.github/workflows/ci.yml` — automated checks.
- `PLAN.md` — deliberately deferred P1/P2 skills.

## Agent Skills format

Each skill is one directory containing `SKILL.md`, with optional `references/` and `scripts/`. The open specification requires top-level `name` and `description`. It does not define `version` as a top-level field; this pack stores the required per-skill version as `metadata.version` (a standard metadata map) to preserve compatibility. See [Agent Skills specification](https://agentskills.io/specification).

## Install for Hermes Agent

Hermes scans its local skill directory, project skill directories, and optional `skills.external_dirs`. See the [official Hermes skills guide](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md) for precedence and discovery details.

### Option A: global install (copy)

```bash
git clone https://github.com/aryasep-a/agent-playbook.git
cd agent-playbook
mkdir -p ~/.hermes/skills
cp -a skills/core ~/.hermes/skills/
cp -a skills/engineering ~/.hermes/skills/
# Add the AI/ML pack only when you want its triggers in the global index:
cp -a skills/ai-ml ~/.hermes/skills/
```

To update a copied installation, run `git pull` in the clone and repeat the `cp -a` commands. Copying an updated category over an existing category replaces same-path files; review local edits first.

### Option B: global install (symlink)

```bash
git clone https://github.com/aryasep-a/agent-playbook.git
mkdir -p ~/.hermes/skills
ln -s "$(pwd)/agent-playbook/skills/core" ~/.hermes/skills/agent-playbook-core
ln -s "$(pwd)/agent-playbook/skills/engineering" ~/.hermes/skills/agent-playbook-engineering
ln -s "$(pwd)/agent-playbook/skills/ai-ml" ~/.hermes/skills/agent-playbook-ai-ml
```

Keep the clone at a stable path. Updating is `git -C /path/to/agent-playbook pull`; restart or refresh the agent if required by your Hermes version.

### Option C: `skills.external_dirs`

Add the repository's `skills` directory to Hermes configuration. This keeps the source under Git and avoids copying files. Example `~/.hermes/config.yaml`:

```yaml
skills:
  external_dirs:
    - ~/src/agent-playbook/skills
```

Hermes can load additional external directories; enable only the categories needed for the active agent profile to keep routing focused. Check the current official guide for configuration precedence and behavior in your installed version.

### Option D: per-project

Copy or symlink only the required category/skill folders into the project-level `.hermes/skills/` directory (or `.agents/skills/` if supported by your Hermes version):

```bash
mkdir -p /path/to/project/.hermes/skills
cp -a /path/to/agent-playbook/skills/ai-ml/* /path/to/project/.hermes/skills/
```

Project skills may require explicit trust before use. From the project root, review and trust the intended skill set with `hermes skills trust`; inspect CLI help for your installed Hermes version and use `hermes skills untrust` to revoke trust. Do not blindly trust a whole directory copied from an unreviewed source.

## Validate and test

Requires Python 3.10+ and the development dependencies:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
python -m pytest -q
```

Deterministic utilities:

- `scripts/estimate_llm.py` estimates decoder-only parameter count and memory terms (weights, gradients, optimizer state, activation heuristic, logits, KV cache). It assumes a bias-free decoder-only/SwiGLU layout unless adapted; it is an estimate, not an allocator measurement.
- `scripts/token_flops_budget.py` calculates effective tokens per optimizer step and the first-order training estimate `6 × N × D`.
- `scripts/dataset_integrity.py` verifies each source document length and its EOS separator in packed token records.
- `scripts/sqlite_dedup.py` performs uniqueness-constrained batch inserts with explicit commit/rollback safety.
- `scripts/ngram_contamination.py` finds normalized train/evaluation n-gram overlaps; matches are candidates for review, not proof of leakage.
- `scripts/pii_scan.py` flags likely email/phone patterns for review; it is triage, not a comprehensive privacy detector.

## Scope of Batch 1

This first release builds the foundational P0 set from the supplied plan (38 focused skills). Additional P1/P2 skills remain in `PLAN.md`; they are intentionally not loaded by default.

## Evidence and references

Primary implementation references are linked from the relevant skill `SKILL.md` files, especially upstream documentation for PyTorch AMP/DDP, SQLite transactions, Python, and FlashAttention hardware support.
