# Model evaluation protocol

Freeze model/tokenizer revisions, data snapshots, prompts, decoding parameters, evaluator version, and random seeds. Include held-out validation loss with its tokenization and masking definition, task-specific generation metrics, human rubric evaluation, and regressions from previous checkpoints.

Check exact and n-gram overlap against training sources. Treat overlaps as candidates requiring source inspection; common phrases can be false positives. Report denominators, sample counts, uncertainty, language/domain coverage, and failure examples. Do not claim broad capability from one benchmark or one prompt.
