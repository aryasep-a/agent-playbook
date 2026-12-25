# Hugging Face Hub release operations

This is a practical checklist for the current Hugging Face Hub CLI. Confirm installed command behavior with hf --help and the relevant subcommand --help before running a destructive or version-sensitive operation.

## Authentication
- Run hf auth login interactively.
- Prefer an interactive login or a secret manager; do not put access tokens in shell history, source files, or CI logs.
- Use a token with only the permissions needed for the target repository.

## Create and upload
Example commands (replace repository and local artifact paths with reviewed release values):

```bash
hf repos create organization/model-name --type model --private
hf upload organization/model-name ./release-artifacts . --commit-message "Prepare model release"
```

For a reviewable contribution, upload to a branch/PR revision using the current CLI's documented --revision and --create-pr behavior. Do not use --delete until the remote diff has been reviewed.

## Verify
- Record the exact Hub commit/revision returned by the upload.
- Download that exact revision into a clean temporary directory using hf download.
- Verify config, tokenizer, model shards, and checksums; run a minimal load and inference test.
- Check the repository file listing for accidental optimizer state, caches, logs, secrets, local paths, and private data.

## Sources
- CLI guide: https://huggingface.co/docs/huggingface_hub/guides/cli
- CLI reference: https://huggingface.co/docs/huggingface_hub/en/package_reference/cli
