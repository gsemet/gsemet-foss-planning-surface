## Description

A new command, `okfreq move`, moves one requirement or many to another scope. The requirement gets a new ID and stays the same requirement: same UUID, same text, same approval. Relations, citations in requirement files and markers in code and tests follow it; the old ID is retired and never reused; a mapping file records which old ID became which new one; and the before/after trace check runs on the result. Until now the only way was `okfreq new` plus `okfreq supersede`, which leaves a retired file behind for every move.

```console
$ okfreq move SwRS-DEMO-CORE-004 --scope export
SwRS-DEMO-CORE-004 -> SwRS-DEMO-EXPORT-001 (scope core -> export, approval kept)
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-004.md
  -> requirements/tiers/swrs/export/SwRS-DEMO-EXPORT-001.md
  owner: alice@example.org -> bob@example.org
Requirements that name it: 2
  requirements/tiers/strs/core/StRS-DEMO-CORE-001.md
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-006.md (approved, approval kept)
Markers: 5 in 2 files
  src/export.py: 1
  tests/test_export.py: 4
Cited elsewhere, not changed: 2
  docs/export.md:12: SwRS-DEMO-CORE-004
  requirements/config.yml:31: SwRS-DEMO-CORE-004
Nothing was written. Pass --yes to apply.
```

- `okfreq move ID --scope SCOPE` moves one requirement; `okfreq move --from FILE` moves many from a mapping of ID to scope.
- Nothing is written without `--yes`.
- A failure or a Ctrl-C puts every file back; a file that cannot be put back is named with its copy. Read-only files are left with their former content and attribute, and no temporary copy stays behind. On Windows a move that has to write or remove a read-only file fails and changes nothing, so a read-only requirement cannot be moved there.
- The reference page, the shipped requirements guideline and the `okfreq` skills name the command as the only way to change an ID.
- `okfreq new` and `okfreq retire` now share their allocation, `retired_ids` and log code with `move`. One visible difference for `retire`: it adds the retired IDs to `config.yml` as text, so long values and lists are no longer folded again.

## Type of Change

- [ ] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [ ] My changes generate no new warnings

## Review

- [x] Independent review of the diff: committed as 6272b93, then the changelog commit 63b7f56

## Deliverables

- The command, its tests, the new requirement `SwRS-OKFSCHEMA-OKFREQ-022` (proposed), and the showcase outcome `move_requirement`.
- `just preflight` passes at 63b7f56 on Windows.
- CI at 63b7f56: the Linux (Python 3.12 and 3.13), Windows and macOS jobs pass.

## Human decisions

- Moving an approved requirement keeps `approved_by` and `approved_at`; the log names the old and the new ID.
- Nothing stays at the old ID but its retired entry and the mapping file: no forwarding requirement.
- When the move gives an approved requirement another owner, it is moved, the approval is kept, and the preview and the log name both owners.

## Autonomous decisions

- The bulk file maps each old ID to its target scope; `okfreq` gives the numbers.
- Each run writes a new mapping file under `requirements/mappings/`, or where `--mapping` says.
- `retire` writes `config.yml` the same way as `move` (see Description).

## Known gaps

- `just preflight` ran locally on Windows only; Linux and macOS are covered by CI alone.
- A Markdown reference-link definition in an unusual place (destination on the next line, inside a quote or a list item, right after a multi-line HTML comment or indented code) gets the new ID but its relative path is not recomputed; the reference page says so.
- A configured source or test folder given as an absolute path outside the project is not scanned: its markers keep the old ID, and `move` does not say so.
- With a case-insensitive `markers.id_pattern`, an ID written in another case is neither rewritten nor listed.
- The reference page's limits do not mention that a read-only requirement cannot be moved on Windows.
- On Linux, if the temporary copy folder could not be opened while being removed, `move` would stop with a Python error (read in the code, not reproduced).
- Moving a requirement that records a known deviation into a scope that follows no standard adds a `W008` warning; the preview does not announce it.
- With an empty `scopes:` key in `config.yml`, `okfreq move` stops with a Python error instead of `unknown scope`.
