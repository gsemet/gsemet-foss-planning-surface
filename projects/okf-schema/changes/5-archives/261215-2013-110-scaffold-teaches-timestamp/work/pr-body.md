## Description

`okf-schema init` and `okf-schema new` now start a bundle with the OKF 0.3 provenance fields instead of the superseded `timestamp`.

- The scaffold `_base.schema.yaml` written by `init` drops `timestamp` and describes `generated`, `verified`, `status` (`draft`, `stable`, `deprecated`), `stale_after` and `sources`.
- `new` writes a `generated` block with `at` set to the current UTC time and `by: ''`, and prints one warning on stderr (exit code 0, kept by `--quiet`) reminding the author to set `generated.by`.
- Docs, the `okf-schema` skill, the requirement scenarios and the feature map are updated, and the public specification no longer lists the timestamp scaffold as a known gap; `validate --strict` after `new` now needs `by` filled first.

Deliverables: tests for the schema, the written block, the warning, `--quiet`, a 0.2 bundle, an existing file and `format` round-trip; the installed-package acceptance test checks the schema and the block.

## Type of Change

- [x] New feature
- [ ] Bug fix
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 2b33e52)
- [x] I have added tests that prove my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Known gaps

- Existing bundles keep their current `_base.schema.yaml`; nothing migrates them.
- The `okfkb` and `okfreq` schemas, the validation codes and `status` checking for types without the base schema are unchanged on purpose.
- **UNVERIFIED:** CI did not run on this head (the base is not `main`); the installed-package acceptance tests are skipped on Windows and were judged by reading.
