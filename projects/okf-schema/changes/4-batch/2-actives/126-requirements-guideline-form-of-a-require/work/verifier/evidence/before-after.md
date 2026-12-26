# Before and after (text only, no screenshot: the change is shipped text and command help)

Before: base `d9831ec` (a wheel built from `git archive` of the base). After: head `de93a04` (a wheel built the same way).
Reproduce: build both wheels under `work/scratch/verify/{distb,dist}` and run `work/verifier/flow.py <work folder> <worktree>`.

| What | Before (`d9831ec`) | After (`de93a04`) |
|---|---|---|
| Guideline installed by `okfreq init`, sections between "Granularity" and "Identities" | none | "Scopes", "Form of a requirement", "Standards the product relies on" |
| `title` description in a new project's `base.schema.yaml` | "Short, imperative summary of the requirement." | "Short present-tense name of the requirement: no imperative, no final period." |
| Example in `okfreq new strs --help` | `okfreq new strs "Readable reports"` | `okfreq new strs "A user reads the requirement coverage"` |
