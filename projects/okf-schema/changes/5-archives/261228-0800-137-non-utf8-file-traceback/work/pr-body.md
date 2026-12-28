## Description

A `.md` file that is not valid UTF-8, or a frontmatter value that the YAML parser cannot build (such as the date `2026-13-45`), stopped the tools with a Python traceback. The tools now report one error that names the file and says what to correct, and they still handle the other files.

- **`okf-schema` and `okfkb`:** on a concept, both faults give `E1` on the file, on standard error where the command does not already print findings. Exit codes match those of invalid YAML; `okfkb get` exits 1, and `trust` on a file that is not UTF-8 keeps its `Error:` line and exit 2. An `index.md` or `log.md` that is not UTF-8 gives `E1` where the command reads it. An impossible date there keeps `W25` (root `index.md`) or `E3` (the others), and `lint` and `okfkb update` now report `E3` instead of a traceback.
- **No rewrite:** `lint`, `index` and `okfkb update` leave the bytes of a file they could not read. No encoding is guessed or converted.
- **`okfreq`:** a requirement with either fault gives one `Error:` line with the file and the cause, exit 1, with nothing changed. So do `validate`, `lint`, `status` and `generate-report` on an `index.md` or `log.md` under `tiers/` that is not UTF-8, and `in-file` and `init --force` on their file. `move` and `purge` still run with such a `log.md` and keep its bytes. `retire` now reads `log.md` before it deletes anything.
- **Schema and configuration files:** a schema with either fault is reported like a schema with a syntax error (`W17`); a configuration file gives `Error: invalid configuration`.
- **`Base.schema.yaml`:** a syntax error in a knowledge base's `_schema/Base.schema.yaml` no longer stops `okfkb validate` and `update` with a traceback; they give `W17`, and `update` leaves `derives_to` as written.
- **Python API:** functions on a whole bundle no longer raise `UnicodeDecodeError` or `ValueError` for these files. `show_bundle` still raises `UnicodeDecodeError`.
- **Documentation, skills and requirements** say the same.

## Type of Change

- [x] Bug fix
- [ ] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 2b14e9e)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (`sphinx-build -W` of `docs/source` clean at 2b14e9e)

## Blast radius

**Medium.** The reading of bundle, schema and configuration files changed in all three CLIs. Behaviour on readable files is meant to stay the same.

## Known gaps

- `okfkb update --check` and `--diff` still write `index.md` files, as they did before this change, with invalid YAML too. The unreadable file itself keeps its bytes.
- An unreadable `tiers/_schema/base.schema.yaml` gives `missing requirement schema` without `(W17 ...)`, as a syntax error in that file does.

## Review

- [x] Code review of the diff: committed as dbd3f99; the head adds only the generated `CHANGELOG.md` line
- [x] Behaviour proved by running the three CLIs on broken files, compared with the base a1b286d, at 2b14e9e
- [x] CI at 2b14e9e: Linux, Windows and macOS pass
