# Agent Playbook

Built by Arya Septian Anggara — AI/ML engineer, Indonesia. Portfolio: https://aryaseptian.my.id · GitHub: https://github.com/aryasep-a · HF: https://huggingface.co/aryasptn-a

A project-neutral operating system for engineering and AI/ML agents. It guides repository discovery, evidence gathering, design, data preparation, training, evaluation, inference, release, and verification. It is a procedural skill pack, not a human curriculum or project-specific prompt.

## Release

Release candidate: **v1.0.0**. The catalog contains 60 focused skills. P2 and scale-dependent topics remain in [PLAN.md](PLAN.md).

## Catalog

| Category | Skills | Purpose |
|---|---:|---|
| core | 19 | Evidence, planning, research, math checks, architecture, documentation, and handoffs |
| engineering | 16 | Repository work, interfaces, implementation, security, config, release, and cost |
| ai-ml | 25 | Data, model math, training, SFT, inference, evaluation, and model release |
| **Total** | **60** | |

**core:** benchmark-methodology, calculation-verification, claim-verification, code-review-qa, context-memory-management, decision-making, evidence-based-reporting, evidence-first, license-source-compliance, planning-prioritization, problem-decomposition, quality-gates, requirement-clarification, self-verification, software-architecture, source-research, systematic-debugging, technical-writing-documentation, test-design.

**engineering:** api-interface-design, clean-code-implementation, codebase-understanding, config-secrets, configuration-contracts, dependency-selection, environment-reproducibility, git-workflow, logging-error-handling, refactoring-safe, release-readiness, resource-cost-planning, safe-operations-permission, scope-control, security-engineering, tool-skill-routing.

**ai-ml:** checkpoint-resume, corpus-cleaning, data-mix-design, dataset-integrity-packing, dataset-license-audit, dataset-versioning, dedup-quality-filter, distributed-training, experiment-design-statistics, hyperparameter-decision, inference-quantization, limited-gpu-runbook, ml-math-applied, model-evaluation, model-release, paper-reading-reproduction, parameter-memory-calculation, pretraining-runbook, scaling-compute-estimation, sft-pipeline, synthetic-data-curation, tensor-shape-reasoning, tokenizer-engineering, training-failure-debugging, transformer-architecture.

## Agent Skills format

Each skill is a directory with a required SKILL.md and optional references/, scripts/, or assets/. The open specification requires top-level name and description. This pack stores its version in metadata.version, a standard string-valued metadata map. See [Agent Skills specification](https://agentskills.io/specification).

## Hermes discovery and priority

Hermes uses progressive disclosure: skill descriptions enter the Level-0 index and the full SKILL.md loads on activation. The documented default skills.index_desc_limit is 60 characters (configurable from 60 to 1024). For 60 skills at a 60-character cap, the theoretical description budget is at most 3,600 characters, approximately 900 tokens using the rough chars/4 heuristic. Run the validator for the measured total.

When duplicate skill names exist, Hermes precedence is **project → local (~/.hermes/skills/) → skills.create_dir → external_dirs**. A higher-priority copy shadows lower-priority copies.

### Recommended global installation

Clone to a stable path, then copy category contents into the local skills directory. Local skills outrank skills.create_dir and external_dirs.

```bash
git clone https://github.com/aryasep-a/agent-playbook.git
cd agent-playbook
mkdir -p ~/.hermes/skills
cp -a skills/core ~/.hermes/skills/
cp -a skills/engineering ~/.hermes/skills/
# Add AI/ML triggers only to profiles that need them:
cp -a skills/ai-ml ~/.hermes/skills/
```

For symlink installation, link category directories into ~/.hermes/skills and keep the clone at a stable location. This preserves the repository's category/skill-name layout:

```bash
mkdir -p ~/.hermes/skills
ln -s /stable/path/agent-playbook/skills/core ~/.hermes/skills/core
ln -s /stable/path/agent-playbook/skills/engineering ~/.hermes/skills/engineering
ln -s /stable/path/agent-playbook/skills/ai-ml ~/.hermes/skills/ai-ml
```

Update the clone with `git pull`. For copy installs, repeat the copy commands after reviewing local edits. For symlinks, pull updates in place.

### Project-level installation

Project skills have the highest precedence. Copy or symlink only the required skill folders into the project's .hermes/skills/ directory:

```bash
mkdir -p .hermes/skills/ai-ml
cp -a /stable/path/agent-playbook/skills/ai-ml/sft-pipeline .hermes/skills/ai-ml/
hermes skills trust
```

Review the trust prompt and installed Hermes CLI help before trusting project content. Use hermes skills untrust to revoke trust where supported.

### skills.create_dir

Hermes supports a configurable skills.create_dir for agent-created skills. It is searched after local ~/.hermes/skills/ and before external_dirs. Do not assume it outranks local skills.

### skills.external_dirs

Add the repository skills directory to ~/.hermes/config.yaml when shared discovery is preferred over priority:

```yaml
skills:
  external_dirs:
    - /stable/path/agent-playbook/skills
```

External directories are lowest priority. A project, local, or skills.create_dir skill with the same name shadows this copy. Non-existent external paths may be silently skipped. External directories are not read-only if the Hermes process has write permission.

### Bundled scripts

Scripts shipped inside a skill are invoked with `${HERMES_SKILL_DIR}/scripts/<script-name>`, so they work after Hermes installs the skill bundle. Skill references are linked relative to the SKILL.md. Repository-root scripts are developer/test entry points; portable runtime copies live inside the relevant skill folder.

## Validate and test

Requires Python 3.10+ and development dependencies:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_skills.py
python -m pytest tests/ -v --tb=short
```

## Deterministic utilities

| Script | Purpose | Limits |
|---|---|---|
| validate_skills.py | Frontmatter, uniqueness, triggers, sections, links, hygiene, index budget | Static checks; not Hermes runtime integration |
| estimate_llm.py | Decoder-only parameter/memory estimate, full logits, and chunked logits tile via --ce-chunk-rows | Architecture heuristic; not all fused-kernel workspace |
| token_flops_budget.py | Effective token budget and first-order 6*N*D FLOPs | Approximation for dense transformer training |
| dataset_integrity.py | EOS/document-length checks for packed token records | Requires source document token lengths |
| sqlite_dedup.py | Transactional exact dedup with rollback | Exact-content dedup only |
| ngram_contamination.py | Candidate normalized train/eval n-gram overlap | Candidate matches need review |
| pii_scan.py | Likely email/phone triage | Regex triage, not comprehensive PII detection |

## Roadmap

See [PLAN.md](PLAN.md) for deferred P2 and scale-dependent skills. They remain out of the default index until distinct triggers and acceptance tests justify promotion.

## License

MIT — see [LICENSE](LICENSE). The skill content and scripts in this repository
are released under the same license; third-party references remain under their
own licenses.

## Official sources

- [Hermes skill authoring](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/developer-guide/creating-skills.md)
- [Hermes skill discovery and precedence](https://github.com/NousResearch/hermes-agent/blob/main/apps/docs/content/en/user-guide/features/skills.md)
- [Agent Skills specification](https://agentskills.io/specification)
