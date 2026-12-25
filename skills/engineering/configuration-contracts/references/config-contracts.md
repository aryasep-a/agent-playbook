# Configuration and CLI contract

Define a single canonical schema. Document required keys, defaults, allowed values, environment-variable mapping, and precedence. Example precedence is CLI > environment > config file > explicit documented defaults; select and test one rule rather than relying on library quirks.

A production-loader test must open the committed sample config and pass through the same loader used by the CLI. A test of a hand-built dictionary does not prove file parsing, key mapping, or default resolution. Add unknown-key, missing-key, invalid-type, invalid-range, and unsupported-backend tests.

Do not silently substitute another dtype, attention backend, device, dataset path, tokenizer, or optimizer. If fallback is an intentional supported mode, make it explicit in config, log the effective choice, and test both branches. Redact secret values from resolved-config output. Store a stable hash of the redacted resolved config with run metadata.
