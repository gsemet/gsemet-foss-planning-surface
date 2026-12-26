## Description

The requirements guideline that `okfreq init` installs explained identities, lifecycle and markers, but said little about what a good requirement looks like. It now tells an author how to write a title, a statement and a user need, where the rationale goes in each tier, what a scope is, and what to specify when the product relies on a published standard.

- Three new sections between "Granularity" and "Identities": "Scopes", "Form of a requirement" and "Standards the product relies on". Nothing is removed; the existing sections gain only pointers to them.
- It is guidance for new and edited requirements. No validation changes, and existing requirements stay valid.
- Two shipped texts that said the opposite are corrected: the `title` description in the schema of a new project (it asked for an imperative) and the "Scopes" row of the `okfreq-setup` skill (it proposed test groups as scopes).
- The titles in the commands people copy (README, how-to, tutorial, `okfreq` skill, help of `okfreq new`) are now present tense, without imperative or final period, for example `okfreq new strs "A user reads the requirement coverage"`.
- Scenario S5 of `SwRS-OKFSCHEMA-OKFREQ-002` states what the installed guideline teaches, and a test reads the shipped guideline for it.
- The how-to's summary of the baseline guideline, the `title` row of the frontmatter reference and the feature coverage map follow; the repository's and the example's copies of the guideline and the example's schema are regenerated.

To get the new guideline in an existing project, run `okfreq init --force` (add the bundle's folder if it is not `requirements/`, `.agents/requirements/` or `.github/requirements/`): it replaces the guideline and leaves the schema, the configuration and the requirements as they are.

Surfaces left alone: packaging and CI (no file added or moved, no dependency or recipe changed); the other `okfreq` skills (they send the agent to the installed guideline and copy none of its text); the other skill families (they do not deal with requirements); this repository's project guideline (no rule to add); release notes and changelog (they belong to the release).

This pull request is stacked on #100.

## Type of Change

- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at `de93a04`, Windows, Python 3.12)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Verification

- Review approved at `de93a04`.
- Behaviour verified at `de93a04` by the real commands, including `okfreq init` in an empty folder and `okfreq init --force` over a project created with 0.21.0.
- No CI: no check listed at `de93a04`.

## Known gaps

- No CI run at this head, because the workflow only runs for pull requests against `main`.
- Not exercised on Windows: the POSIX-only acceptance tests, the installed-wheel install test, and the byte-exact use-case diagram of the example.

## Internal references

CR-126, batch-03. Stacked on the CR-124 branch.
