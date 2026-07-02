# Evals

This directory contains lightweight smoke tests for the repository setup and
future skill evaluation cases.

The current evals are not a full benchmark. They are prompts that a maintainer
can run manually or adapt to a formal skill-evaluation workflow.

Suggested future layout:

```text
evals/
  cases/       JSON prompt sets and expected properties
  fixtures/    Non-confidential input files
  results/     Local generated outputs, ignored by git if added later
```

Use non-confidential fixtures only.

