## Description

The requirements guideline that `okfreq init` installs explained identities, lifecycle and markers, but said little about what a good requirement looks like. It now tells an author how to write a title, a statement and a user need, where the rationale goes in each tier, what a scope is, and what to specify when the product relies on a published standard.

- Three new sections between "Granularity" and "Identities": "Scopes", "Form of a requirement" and "Standards the product relies on". Nothing is removed; the existing sections gain only pointers to them.
- It is guidance for new and edited requirements. No validation changes, and existing requirements stay valid.
- Two shipped texts that said the opposite are corrected: the `title` description in the schema of a new project (it asked for an imperative) and the "Scopes" row of the `okfreq-setup` skill (it proposed test groups as scopes).
- The titles in the commands people copy (README, how-to, tutorial, `okfreq` skill, help of `okfreq new`) are now present tense, without imperative or final period.

To get the new guideline in an existing project, run `okfreq init --force`: it replaces the guideline and leaves the schema, the configuration and the requirements as they are.

Surfaces left alone: packaging and CI (no file added or moved, no dependency or recipe changed); the other skills (they send the agent to the installed guideline and copy none of its text); this repository's project guideline (no rule to add); release notes and changelog (they belong to the release).

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [ ] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Internal references

CR-126, batch-03. Stacked on the CR-124 branch.
