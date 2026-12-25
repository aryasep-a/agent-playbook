# Changelog

## [1.0.0] - 2026-12-25

### Added
- Promoted the operational skill pack from Batch 1 to a release-ready 60-skill catalog across core, engineering, and AI/ML.
- Added applied ML math, paper reproduction, experiment statistics, data mix design, dataset versioning, hyperparameter selection, SFT, synthetic data curation, inference quantization, and model release workflows.
- Added architecture, API design, safe refactoring, secrets/configuration, logging/error handling, security engineering, technical documentation, release readiness, resource planning, license compliance, and context handoff workflows.
- Added portable skill-local copies of deterministic scripts, invoked through HERMES_SKILL_DIR.
- Added chunked cross-entropy logits memory estimation through --ce-chunk-rows, including full-logits reference and chunked-tile peak outputs.
- Expanded validator for Hermes Level-0 description budget, local-path/PII markers, placeholders, metadata, sections, and relative links.
- Updated Hermes installation guidance for project/local/create_dir/external_dirs precedence.

### Changed
- Documented Hermes priority as project → local (~/.hermes/skills/) → skills.create_dir → external_dirs.
- Clarified that external_dirs is lowest priority and local/project installation is preferred when the playbook must win duplicate-name resolution.
- Documented version as metadata.version to remain compatible with the open Agent Skills metadata map.

### Verified gates
- Exact command outputs and final CI run are recorded in the release PR after the candidate commit is tested.
