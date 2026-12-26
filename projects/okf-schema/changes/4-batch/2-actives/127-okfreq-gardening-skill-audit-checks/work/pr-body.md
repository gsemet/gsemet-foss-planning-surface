## Description

A software requirement in force could have no `@implements_req` marker and no okfreq check said so. `okfreq validate` and `okfreq lint` now warn about it, in every project, and a project can make it an error. The `okfreq-gardening` skill, which checked that markers and links exist, now also audits whether they mean something.

- **Warning `W006`**: a requirement of a leaf tier that is not `draft`, `deprecated` or `superseded`, has no annotation exemption, and lacks an implementation marker, a test marker or both. It does not change the exit code. The marker scan now runs in every coverage mode.
- **Setting `missing_markers`** in `config.yml`: `warning` (default) or `error`; any other value is refused. `okfreq init` does not write it. This repository sets `error`.
- **Audit reference** `skills/okfreq-gardening/references/audit.md`: marker placement, tests against scenarios, parent fit, StRS consistency, missing StRS, readability of StRS, large bundles. The audit is read-only.
- Fixed on paths the scan now reaches in every mode: an empty `derives_from:` in a tier, a `markers.id_pattern` with leading inline flags or one that cannot be used in a marker pattern, a `scopes` that is not a mapping, and a scope folder given as an absolute path outside the project. Such a folder is no longer scanned: a scan warning names the scope and the key, and no absolute path reaches a generated field. It crashed `okfreq trace` and `okfreq update-coverage` before.
- Documentation, the public specification, the `okfreq` and `okfreq-setup` skills, the shipped requirements guideline, two requirement scenarios and the `okfreq` showcase example follow.

`okfreq trace`, `okfreq update-coverage` and the keys of the reports are unchanged. The reports still list drafts and retired requirements as missing markers, so their counts can be higher than the number of `W006`.

**Upgrade note:** a project with requirements in force that lack a marker now sees warnings, and `okfreq validate --json` lists them in `warnings`.

This pull request is stacked on #103.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [ ] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at `bac9373`, Windows, Python 3.12)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Verification

- Review approved at `bac9373` (carried from `daf5f8f`).

## Internal references

CR-127, batch-03. Stacked on the CR-126 branch.
