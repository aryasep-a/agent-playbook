# Roadmap: post-Batch 1 skills

Batch 1 in this repository implements the staged foundations (Stages 1–4) plus explicitly promoted P0 safeguards for free-tier LLM training. The remaining catalog is intentionally deferred so the default skill index does not turn into an 81-entry keyword fog.

## P1: next delivery batch

### Core and engineering
- `estimation-risk`: estimate delivery time, operational risk, resource and cost ranges.
- `rapid-domain-learning`: enter a new technical domain through official terminology, docs, and tested mental models.
- `technical-writing-documentation`: README, API docs, decision records, changelogs, model cards, and runbooks.
- `explanation-teaching`: adapt technical explanation to audience and task.
- `summarization-synthesis`: synthesize multiple sources while retaining disagreement and uncertainty.
- `software-architecture`, `api-interface-design`, `data-modeling`: modular boundaries, stable interfaces, and schema design.
- `refactoring-safe`, `config-secrets`, `logging-error-handling`, `security-engineering`: safe structural change, secret handling, observability, and security checks.
- `product-requirements`: convert product ideas into requirements, constraints, and acceptance criteria.
- `data-analysis`, `data-cleaning-validation`, `math-modeling`, `statistics-experimentation`, `license-source-compliance`.
- `context-memory-management`, `automation-scripting`, `ci-cd`, `deployment-release`, `release-readiness`, `resource-cost-planning`.

### AI/ML
- `ml-math-applied`, `paper-reading-reproduction`, `experiment-design-statistics`, `dedup-quality-filter`, `data-mix-design`, `dataset-versioning`, `hyperparameter-decision`.
- `sft-pipeline`, `synthetic-data-curation`, `inference-quantization`, `model-release`, `huggingface-operations`, `ai-repo-hygiene`.

## P2: later / scale-dependent

- `data-visualization`, `paper-literature-review` deep-dive, `ux-ui-principles`, `prototyping-user-validation`, `feedback-analysis`, `monitoring-incident`.
- Advanced training: FSDP/ZeRO, tensor/pipeline parallelism, alignment/preference optimization (DPO/ORPO/KTO), RLHF/RLVR, and specialized inference serving.
- Optional plug-in domains: web, mobile, backend-cloud, data-science, game-dev, cybersecurity, business-finance, content-media, and education.

## Promotion rule

Promote a roadmap item only when there is a repeated task family, a clear routing trigger, a narrow procedure, verifiable evidence requirements, and an acceptance test for the skill itself. Merge overlapping triggers before adding another Level-0 entry. A new skill must not exist merely to restate a paragraph from another skill.

## Batch 1 acceptance

- [ ] All `SKILL.md` files have valid Agent Skills frontmatter and a routable description.
- [ ] Each skill has the seven required procedure sections and stays below 500 lines.
- [ ] LLM precision/hardware, DDP, config fail-fast, EOS packing, SQLite commit safety, eval contamination, and PII false-positive tests are covered.
- [ ] Deterministic scripts and pytest verify known cases and edge cases.
- [ ] CI runs the validator and pytest on pushes and pull requests.
