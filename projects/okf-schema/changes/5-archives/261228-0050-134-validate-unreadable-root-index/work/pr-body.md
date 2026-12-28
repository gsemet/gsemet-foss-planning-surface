## Description

`okf-schema validate` now warns about four cases that OKF 0.3 refuses and that passed without a word, even with `--strict`. Each warning names the file and says what to change.

| Code | Case |
|------|------|
| `W25` | The frontmatter of the root `index.md` cannot be read |
| `W26` | A line that opens or closes the frontmatter is not exactly `---` |
| `W27` | An `index.md` has no section of links |
| `W28` | A `log.md` has entries and no date heading |

- A project that is valid today starts to fail only with `--strict`. `okfkb validate` still exits 0 on these codes, and `okfreq` reports `W25`, `W26` and `W28` (not `W27`, because `okfreq lint` writes the indexes).
- With one of these codes and no error, the last line of `okf-schema validate` no longer calls the bundle conformant.
- A root `index.md` with a date that does not exist, such as `2026-13-45`, no longer ends `validate`, `lint`, `okfkb validate`, `okfkb update`, `okfreq validate` or `okfreq lint` with a traceback.
- The documentation, skills and requirements describe the four codes. The conformance and warning statements that were wrong are corrected.

Where the change shows:

- Requirements: `SwRS-OKFSCHEMA-CORE-001`, `SwRS-OKFSCHEMA-OKFKB-004` and `SwRS-OKFSCHEMA-OKFREQ-014`.
- Documentation: `README.md`, `docs/source/reference/validation-codes.md` and `docs/source/reference/okf-schema-vs-spec.md`.
- Skills and scaffold: `skills/okf-schema/SKILL.md`, `skills/okfkb/SKILL.md`, `skills/okfreq/references/operations.md` and the knowledge base guideline that `okfkb init` installs.
- Example command: `okf-schema validate --strict --path <bundle>`.
- `examples/` is unchanged: its bundles get none of the four codes.
- Validation: `just preflight` passes at 57f7d86, and CI is green on Linux and Windows at that commit. The macOS job got no runner.
- Blast radius: moderate. Every `validate` and `lint` run can print the new warnings; the new warnings change exit codes only with `--strict`.

## Type of Change

- [x] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings

## Known gaps

- A link that sits in prose under a heading of an `index.md` counts as a section of links.
- Entries above the first date heading of a `log.md` are not reported.
- In a `log.md` that has a date heading, a date written another way is not checked.
- A link inside a code block indented by four spaces counts as a link.
- A concept with a date that does not exist still ends with a traceback.

## Human decisions

- The four cases are warnings everywhere: no project that is valid today starts to fail, except with `--strict`.

## Autonomous decisions

- With one of the new codes, `validate` no longer says "conformant"; exit codes do not change.
- `okfreq` leaves out `W27`, as it does `W4` (a folder with no `index.md`), because `okfreq lint` writes the indexes.
- A block that is never closed gives `W25` only when a `key:` line follows the first `---`. A byte order mark gives `W25` only when a frontmatter block follows it.
- An image does not count as a link for `W27`.
- `CHANGELOG.md` also gets the missing `v0.22.0` heading, as its generator writes it.
