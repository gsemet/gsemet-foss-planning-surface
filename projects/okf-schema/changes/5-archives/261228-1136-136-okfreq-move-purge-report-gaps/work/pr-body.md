## Description

`okfreq move` and `okfreq purge` now say what they did not see or could not rewrite.

- **Folders outside the project.** When a `source_dirs` or `test_dirs` folder is an absolute path outside the project, both commands print the scan warning, in the preview and with `--yes`. The folder's path is never printed or written.
- **IDs in another case** (only with a case-insensitive `markers.id_pattern`). `move` rewrites the markers and lists the other mentions; `purge` lists both and does not block.
- **`W008`.** The preview of a move announces each `W008` warning (a `known_deviation` in a scope that follows no standard) that the move would add.
- **Link definitions in unusual places.** Their paths are computed again; those that cannot be rewritten safely are listed under `Link definitions to check by hand`.
- **Leading commas.** A purge no longer leaves a comma alone on a line where it removes an item.
- **Speed.** One file-link index is built per plan instead of one per requirement, and the check after `--yes` no longer loads the requirements a second time.

No exit code changes for a case that works today. No runtime dependency is added.

Blast radius: medium. Only `okfreq` is touched, but `move` now rewrites more text than before (link definitions, markers in another case), in files that `move --yes` writes.

Speed of `purge`, on a generated bundle of 1,336 requirements, 672 retired (Windows, Python 3.12, three alternated runs, median; before is a1b286d, after is this change on it, measured before the rebase. One run of each at 0223a19 against 727a8bf: preview 53.9 to 21.1 s, `--yes` 46.9 to 39.0 s). The machine was fully loaded by other work, so compare the two columns, not the absolute seconds:

| seconds | before | after |
|---|---|---|
| preview | 95.1 | 45.0 |
| `--yes` | 102.3 | 57.4 |

The new code was faster in all six pairs; the ratio varies too much under that load to quote one. Under the profiler, the main cost before was listing the Markdown files of `tiers/` again once for each requirement that stays; what remains is mostly YAML parsing. Reports, written files and the refusal are identical before and after on that bundle.

## Type of Change

- [x] Bug fix
- [x] New feature
- [ ] Breaking change
- [x] Documentation update
- [ ] Refactoring

## Checklist

- [x] I have run `just preflight` and all checks pass (at 0223a19, on Windows)
- [x] I have added tests that prove my fix is effective or my feature works
- [x] I have updated the documentation accordingly
- [x] My changes generate no new warnings (`just preflight` at 0223a19: no warning from the docs build or the requirements report)

## Requirements and pages

- Requirements amended: `SwRS-OKFSCHEMA-OKFREQ-022` and `-025`, with the tiers log.
- Pages: `okfreq-cli.md`, `okfreq-configuration.md`, the feature coverage map (where a lost "and" is also put back) and the `okfreq` skill's `operations.md`.
- `okfreq-cli.md` now says that a read-only requirement cannot be moved on Windows.
- `CHANGELOG.md` lists the change.

## Verification

At 0223a19, `okfreq move` and `okfreq purge` were run on disposable projects and compared with `origin/main` (727a8bf): each behaviour above holds. `just preflight` passed on Windows, and CI `preflight` (3.12, 3.13) and `cross-platform (windows-latest)` passed.

## Existing tests

No expected text of an existing test changed; the test files only gain tests.

## Surfaces left unchanged

- Shared requirements guideline: no step or rule of the move and purge workflow changes.
- Scaffold in `src/okf_schema/data/`: the defaults of a new project do not change.
- `examples/okfreq-examples/`: it has no folder outside the project, unusual definition or case-insensitive pattern, so its output is the same.

## Decisions

- A purged item alone on its line with a leading comma leaves with its whole line, its own comment included.
- `Link definitions to check by hand` holds only definitions that CommonMark reads and that are not rewritten. Lines it reads as text, code or HTML are not listed, so that text stays text.
- A path that holds a Markdown link of its own has the inner link rewritten; the definition is listed only when its whole path would change too.

## Known gaps

- `just preflight` was run locally on Windows only; Linux is covered by the CI `preflight` jobs at 0223a19.
- macOS is not covered at 0223a19: GitHub never gave the non-blocking job a runner.
- A reference definition whose path is written with a backslash escape or an HTML entity does not have its path computed again and is not listed (an old ID written plainly in it is still replaced); inline links behave the same, as before this change.
- `okfreq-cli.md` and the skill's `operations.md` word the inner-link limit more broadly than the code: such a definition is listed only when its whole path would change too.
- The check of the definition reader against a CommonMark parser uses random bodies from a small vocabulary: evidence, not a proof.

## Review

- [x] Reviewed with no blocking finding at 0223a19.
