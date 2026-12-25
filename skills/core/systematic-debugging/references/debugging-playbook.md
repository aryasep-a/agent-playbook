# Debugging playbook

1. Preserve the first failing output and the last known-good revision.
2. Reproduce with fixed inputs, seed, environment, and command.
3. Reduce the failure without removing the suspected behavior.
4. Write competing hypotheses and a discriminating test for each.
5. Change one cause at a time; avoid unrelated cleanup.
6. Add a regression test that fails on the old behavior.
7. Run targeted tests, the broader suite, and a diff review.

For training failures, preserve the exact batch, step, resolved config, checkpoint, GPU telemetry, and non-finite tensor location before restarting.
