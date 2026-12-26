## Description

A software requirement in force could have no `@implements_req` marker and no okfreq check said so. `okfreq validate` and `okfreq lint` now warn about it, in every project, and a project can make it an error. The `okfreq-gardening` skill, which checked that markers and links exist, now also audits whether they mean something.

- **Warning `W006`**: a requirement of a leaf tier that is not `draft`, `deprecated` or `superseded`, has no annotation exemption, and lacks an implementation marker, a test marker or both. It does not change the exit code. The marker scan now runs in every coverage mode.
- **Setting `missing_markers`** in `config.yml`: `warning` (default) or `error`; any other value is refused. `okfreq init` does not write it. This repository sets `error`.
- **Audit reference** `skills/okfreq-gardening/references/audit.md`: marker placement, tests against scenarios, parent fit, StRS consistency, missing StRS, readability of StRS, large bundles. The audit is read-only.
- Fixed on paths the scan now reaches in every mode: an empty `derives_from:` in a tier, a `markers.id_pattern` with leading inline flags or one that cannot be used in a marker pattern, a `scopes` that is not a mapping, and a scope folder given as an absolute path outside the project. Such a folder is no longer scanned and no such path is written into a requirement; when it exists, the scan warning names the scope and the key, not the path. Before, such a folder holding a marked file crashed `okfreq trace` and `okfreq update-coverage`.
- Documentation, the public specification, the `okfreq` and `okfreq-setup` skills, the shipped requirements guideline, two requirement scenarios (`SwRS-OKFSCHEMA-OKFREQ-005` S7, `SwRS-OKFSCHEMA-OKFREQ-008` S5) and the `okfreq` showcase example (`just refresh-okfreq-examples`) follow.

Apart from the fixes above, `okfreq trace`, `okfreq update-coverage` and the keys of the reports are unchanged. The reports still list drafts and retired requirements as missing markers, so their counts can be higher than the number of `W006`.

**Upgrade note:** a project with requirements in force that lack a marker now sees warnings, and `okfreq validate --json` lists them in `warnings`.

This pull request is stacked on the branch of #103, which has since merged.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at `f062ed3`, Windows, Python 3.12)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Verification

- Review approved at `bac9373` (carried from `daf5f8f`: changelog commit and clean rebase), and the documentation correction on top of it, committed as `f062ed3`.
- Behaviour verified at `f062ed3` (the documentation correction judged there, the rest carried from `bac9373`) by the real commands on disposable projects, and by following the installed gardening skill on a project with planted defects (the same agent planted and audited them, so it was not a blind audit).
- No CI: no check listed at `f062ed3`.

## Known gaps

- No CI run at this head, because the workflow only runs for pull requests against `main`; the 16 POSIX acceptance tests, skipped by the Windows run, have not run.
- A scope folder given as an absolute path outside the project that does not exist still gives the `missing directory` warning with its full path, which the wording of the configuration reference does not cover.
- The JSON report still copies the configured scope folders, absolute ones included, as before this change.
- With a `(?i)` `markers.id_pattern` and StRS main paths, `okfreq generate-report --html-single` still fails; it already failed on such a pattern before.
- With a `markers.id_pattern` that cannot be used in a marker pattern and the default level, no `W006` is given and `okfreq validate` does not say the check was skipped.

## Human decisions

- A missing marker is a warning for every project, which does not change the exit code, and a setting in `config.yml` turns it into an error. This repository turns it on.

## Internal references

CR-127, batch-03. Stacked on the CR-126 branch.
