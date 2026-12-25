# Roadmap and release scope

## v1.0.0 completed

### Batch 1 foundations
- [x] Constitution and evidence-first contract.
- [x] Core planning, source research, verification, QA, and debugging.
- [x] Engineering repository, configuration, dependency, Git, safety, and test procedures.
- [x] AI/ML architecture, data integrity, training, DDP, hardware/precision, evaluation, and checkpoint foundations.
- [x] Deterministic calculators, dataset integrity, SQLite dedup, n-gram contamination, PII triage, pytest, and CI.

### Promoted P1 capabilities
- [x] ml-math-applied
- [x] paper-reading-reproduction
- [x] experiment-design-statistics
- [x] dedup-quality-filter
- [x] data-mix-design
- [x] dataset-versioning
- [x] hyperparameter-decision
- [x] sft-pipeline (chat templates, loss masking, LoRA/QLoRA/PEFT)
- [x] synthetic-data-curation
- [x] inference-quantization (prefill/decode, KV cache, GGUF/AWQ/GPTQ/FP8)
- [x] model-release (includes Hugging Face publishing operations and AI repository hygiene)
- [x] software-architecture
- [x] api-interface-design
- [x] refactoring-safe
- [x] config-secrets
- [x] logging-error-handling
- [x] security-engineering
- [x] technical-writing-documentation
- [x] release-readiness (includes CI/CD release gates)
- [x] resource-cost-planning
- [x] license-source-compliance
- [x] context-memory-management

## Post-v1.0.0 roadmap (P2 / scale-dependent)

Promote only when there is a repeated task family, a unique routing trigger, a narrow procedure, evidence requirements, and acceptance tests. Merge overlap rather than creating duplicate skills.

### Core and product
- estimation-risk and rapid-domain-learning (may merge into planning/source-research if triggers overlap)
- explanation-teaching and summarization-synthesis
- product-requirements and product discovery
- advanced data analysis/visualization and data modeling
- UX/UI principles, prototyping, and user validation
- feedback analysis and monitoring/incident response

### Advanced AI/ML
- FSDP/ZeRO, tensor parallelism, pipeline parallelism, expert parallelism
- DPO/ORPO/KTO, RLHF/RLVR, and specialized alignment workflows
- Advanced inference serving, continuous batching, speculative decoding, routing, and cache management
- Deep literature-review workflows and benchmark governance
- Specialized multimodal training and evaluation

### Optional domain packs
- Web/mobile/backend-cloud, data science, game development, cybersecurity, business/finance, content/media, and education.

## Release policy

- Every released SKILL.md uses metadata.version = "1.0.0".
- Keep SKILL.md under 500 lines; move long technical detail to references and deterministic operations to scripts.
- Keep the default Hermes index compact. Default index description cap is 60 characters; validator budgets the sum of truncated descriptions.
- A new skill must not duplicate another skill's trigger or merely restate its procedure.
- No P2 item is a v1.0.0 blocker unless it becomes a demonstrated correctness, safety, or release requirement.
