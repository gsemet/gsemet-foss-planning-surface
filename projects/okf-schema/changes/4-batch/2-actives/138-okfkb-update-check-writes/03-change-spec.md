# okfkb update --check and --diff write nothing

## Goal

`okfkb update --check` and `--diff` promise to change no file. They still create and rewrite the
`index.md` files. After this change they write nothing, and they say what the real run would do to the
indexes too.

## Baseline

`main` at 43f2217 (0.23.0). On a new knowledge base with one unlisted Finding:

- `okfkb update kb --check` rewrites `kb/index.md`, creates `kb/findings/index.md`, and exits 1 for the
  lint change only.
- `okfkb update kb --diff` does the same, and shows no index in its diff.
- `okf-schema lint --check` writes nothing.

The cause is in `update_bundle` (`src/okf_schema/api.py`): `index_bundle(bundle)` is called without
`check` or `diff`. `rewrite_superseded_links` and `lint_bundle` receive theirs.

`docs/source/reference/kb-commands.md` and the docstring of `update` already say that the two options
write nothing.

## What changes: `okfkb update`

1. With `--check`, with `--diff` and with both, no file or folder of the bundle is created, changed or
   removed. `update_bundle(check=True)` and `update_bundle(diff=True)` do the same.
2. The index actions (`updated`, `created`, `unchanged`, `skipped`) and their warnings are those that the
   real run would give on the same files. The summary that a parent index takes from the index of a
   subfolder is computed from the text that the run would write there, not only from the file on disk.
3. `--check` names each index that would change, one line each, as it does for `Would lint:`. The line
   `Index: …` stays.
4. `--check` exits 1 when anything would change: an index created or updated, a link to a superseded
   concept rewritten, or a file linted. It prints "All files are properly linted." and exits 0 only when
   nothing would. An index that is `skipped` is not a change.
5. `--diff` also shows the unified diff of each index that would change (from an empty file when it would
   be created) and of each link that would be rewritten. Its exit code stays 0.
6. After a real `okfkb update`, `okfkb update --check` exits 0.
7. A real `okfkb update` and `okf-schema index` do not change: same files, same output, same exit codes.

`index_bundle` may gain `check` and `diff` parameters, with defaults that keep its present behaviour.
`okf-schema index` gets no new option.

`okf-schema kb update` is the same command and follows.

## What changes: `okfreq`

When `requirements/tiers/_schema/base.schema.yaml` exists and cannot be read (not UTF-8, a syntax error,
an impossible value), the `missing requirement schema` line names the cause, as it does for the
schema of a requirement type: `… (W17 …)`. The exit code does not change. A file that is really absent keeps
its present line.

## Documentation, skills and requirements

- `docs/source/reference/kb-commands.md`: `--check` (indexes and links included, exit 1), `--diff` (indexes
  and links included), an example of the output of `--check`.
- `docs/source/reference/validation-codes.md`, `docs/source/reference/api.md`, `docs/spec/okf-kb.md`,
  `docs/source/reference/okfreq-cli.md`: where they describe one of these behaviours.
- Docstrings of `update`, `update_bundle` and `index_bundle`, with `versionchanged`.
- `skills/okfkb/` and `skills/okfreq/references/operations.md`: the same facts for agents. An agent can run
  `okfkb update --check` with no effect on the files.
- Requirements: a scenario in `SwRS-OKFSCHEMA-OKFKB-004` (the two options write nothing and report
  everything). `SwRS-OKFSCHEMA-OKFREQ-014` or the requirement that covers `W17` when its text needs it.
  Markers with the fragment, generated fields refreshed, an entry in `requirements/tiers/log.md`.
- `docs/source/explanation/project-feature-coverage.md`: the row of the managed update.
- `CHANGELOG.md`: a `### Fix` entry in the unreleased section. The heading of 0.23.0 (2026-12-28) is given to
  the entries that shipped in it.
- Release notes are written by the version pull request, not here.

## Tests to have

- Both options, together and apart, on bundles with: a missing index, a stale one, a damaged one (skipped),
  nested folders whose parent takes the summary of a new index, a link to a superseded concept, an
  `index.md` that is not UTF-8. The bytes and the list of files are equal before and after.
- For each bundle, the actions reported by `--check` equal those of the real run that follows.
- Exit 1 for an index alone, exit 1 for a link alone, exit 0 after a real run.
- Each new test of the defect fails on 43f2217.

## Out of scope

- A `--check` or `--diff` option for `okf-schema index`.
- What a real update writes.
- Any other `okfreq` message.
