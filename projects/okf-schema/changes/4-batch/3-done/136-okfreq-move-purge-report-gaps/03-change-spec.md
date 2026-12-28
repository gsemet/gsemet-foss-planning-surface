# okfreq: move and purge say what they did not see or rewrite

Project: okf-schema. Destination: running batch batch-04. The release itself is out of scope.
Base: `origin/main` at `6d01bc2` (0.22.0) or later. Line numbers below are those of `6d01bc2`.

## Goal

The first versions of `okfreq move` and `okfreq purge` left known gaps. After this change:

- both commands say what they did not see or could not rewrite;
- a purge leaves tidy lists, and is faster on a large bundle if a contained fix exists.

## Decisions

From `02-answers.md`:

1. **Folder given as an absolute path outside the project:** `move` and `purge` show the existing scan
   warning in the preview and in the result. No path is written into a requirement.
2. **Case-insensitive `markers.id_pattern`:** an ID that the trace scan recognises as a marker is
   rewritten with the new ID; any other mention in another case is listed with the citations left to
   the user.
3. The preview of `move` announces each `W008` that the move would add.
4. The reference page says that a read-only requirement cannot be moved on Windows.
5. **Reference-link definitions in an unusual place:** the path is computed again where the parser can
    locate the definition safely; what remains is listed by the command, not only documented.
6. **Purge, leading commas:** no line with only a comma is left.
7. **Purge, slow:** profile it on a generated bundle of about 1,300 requirements, half retired. Fix the
    main cost if the change stays contained, and give the times before and after. No promised figure.
8. No exit code changes for a case that works today.

## What changes

### 1. Folders that are not scanned

`_scanned_directories` already gives the warning
`scope NAME: a folder of source_dirs outside the project is not scanned` (or `test_dirs`), without the
path.

- The report of `move` and the report of `purge` show it, so it appears in the preview and with `--yes`:

  ```text
  Warning: scope core: a folder of source_dirs outside the project is not scanned
  ```

- In `move`, it follows the `Markers:` block. In `purge`, it comes before `Cited elsewhere, not changed`.
- The same line is printed once. The `missing directory` warning is not added to these reports.
- Neither the path of the folder nor this warning is written into a requirement, the log or the mapping
  file.

### 2. IDs in another case

This applies to `okfreq move` when `markers.id_pattern` is case-insensitive, that is when it opens with
global flags that include `i`, such as `(?i)(swrs|strs)-[a-z0-9-]+-\d+`. The default pattern has no
such flag: nothing changes for it.

- **Markers.** In the scanned files, a marker whose ID is a moved one in another case gets the new ID, as
  `config.yml` spells it. It is counted in the `Markers:` block.
- **Other mentions.** Any other whole mention in another case, in a requirement or in any file that is read
  for citations, is not changed. It is listed under `Cited elsewhere, not changed` as it is written in
  the file.
- **Exact IDs win.** A text that is exactly the ID of another requirement of the bundle is that
  requirement: it is neither rewritten nor listed.
- **The trace check must accept these markers.** `marker_scan` compares IDs exactly, so such a marker is in
  `missing_ids` before the move and counts for the new ID after it. Without care, `_check` sees evidence
  gained and rolls the whole move back. The count of before used by `apply_move` therefore includes
  the markers that the plan rewrites in another case. Any other gain or loss still fails the check.
- The reference page says that a comparison made by hand, with `okfreq trace-compare` and two saved
  traces, shows these markers as gained.

**Purge.** With such a pattern, `okfreq purge` lists a marker or another mention that names a purged
requirement in another case under `Cited elsewhere, not changed`. It does not block the purge: no exit
code changes.

With any other pattern, nothing changes.

### 3. `W008` in the preview of a move

A move adds a `W008` when the requirement has a `known_deviation`, is not retired, leaves a scope that
follows a standard and goes to one that follows none.

- The report of `move` prints each `W008` that `okfreq validate` would give after the move and did not give
  before, with the same text, the new ID and the new file. The file is shown relative to the project,
  like the others in the report.
- The text comes from `_deviation_findings` (`core.py`), not from a copy of the rule.
- A requirement that already has a `W008` in its old scope adds none, and is not announced.
- It is an announcement: the exit code and the move do not change.

### 4. Reference definitions in an unusual place

`_destinations` (`move.py`) skips these definitions today. The old ID in them is replaced, but the path is
not computed again:

- destination on the next line;
- in a quote (`> [a]: path`);
- on the line of a list marker (`- [a]: path`);
- indented four spaces or more in a list item;
- right after a multi-line HTML comment or indented code, with no blank line between;
- right after one of these.

Changes:

- **Computed again** when the definition can be located safely: CommonMark reads a definition at that
  place, it is outside a fence, inline code and indented code, and its destination passes the tests that
  the usual definitions already pass (an existing file, or a text that looks like a path).
- **Listed** otherwise. A line that has the shape of a definition, whose path the move should change, and
  that was not rewritten, is listed in the preview and in the result. The block is there only when it
  has an entry:

  ```text
  Link definitions to check by hand: 1
    requirements/tiers/swrs/export/SwRS-SHOP-EXPORT-001.md:42: ../core/SwRS-SHOP-CORE-006.md
  ```

  File and line follow the convention of `Cited elsewhere`: the new file, and the line in the text read.
- **Text stays text.** `[Note]: values are rounded`, a line inside a running paragraph and code are not
  links. The cases of `test_prose_that_looks_like_a_link_is_not_one` pass unchanged.
- No runtime dependency is added: a new one is a question for the Chief of Staff (batch brief).

### 5. Leading commas after a purge

`_flow_item_cuts` (`purge.py`) takes the item and the comma that follows it. In a list with leading commas,
the comma of the removed item stays alone on its line:

| Before | Today, without B | Wanted |
|---|---|---|
| `[⏎  A⏎  , B⏎  , C⏎  ]` | `[⏎  A⏎  , ⏎  C⏎  ]` | `[⏎  A⏎  , C⏎  ]` |

- An item that is alone on its line with its leading comma leaves with the whole line, its own comment
  included, as in a list with trailing commas.
- This holds for one middle item, several in a row, and the last one, in LF, CRLF and CR files.
- A line that held only a comma before the purge is the author's layout and stays.
- The other layouts of `_LISTS` in `tests/test_okfreq_purge.py` give the same result as today.

### 6. Speed of a purge

- Profile `okfreq purge` without and with `--yes` on the bundle that `_large(tmp_path, 672)` of
  `tests/test_okfreq_purge.py` generates: 1,336 requirements, 672 retired. The request measured about
  15 s and 25 s on Windows.
- Fix the main cost when the change stays contained: no new dependency, no change of output, of refusals
  or of the all-or-nothing order.
- The pull request gives the profile in short, and the times before and after on the same machine, for the
  preview and for `--yes`. When no contained fix exists, it says so with the profile, and the code stays.

### 7. Documentation, skills and requirements

- `docs/source/reference/okfreq-cli.md`:
  - "Move a requirement": the new lines of the report, IDs in another case, the paragraph **Limit** on
    reference definitions (now only what is listed), and in "Limits": on Windows, a read-only
    requirement cannot be moved, because Windows does not delete a read-only file; the move fails with
    `Nothing was changed.`; remove the attribute first;
  - "Purge retired requirements": the scan warning and IDs in another case.
- `docs/source/reference/okfreq-configuration.md`: the paragraph on absolute paths (`move` and `purge` show
  the warning).
- `skills/okfreq/references/operations.md`: the same facts for an agent, in "Move a requirement" (its
  paragraph "Check by hand" now starts from the list that the command prints) and in the purge
  procedure.
- Requirements, amended in place, no new ID:
  - `SwRS-OKFSCHEMA-OKFREQ-022`: another case (S1), what the preview adds (S3);
  - `SwRS-OKFSCHEMA-OKFREQ-025`: the scan warning and another case (S1), the list layout (S2).

  `requirements/tiers/log.md` gets its entry, and generated fields and indexes are refreshed.
- `docs/source/explanation/project-feature-coverage.md`: the rows of these requirements, where the text
  changes.
- Reviewed, with no change expected: the shared guideline, the scaffold in `src/okf_schema/data/` and
  `examples/okfreq-examples/`. The pull request gives the reason for each surface left as it is.

## Out of scope

- Tracebacks, warnings by code, the folder of copies and `config-merge`: change request
  `okfreq-move-leftovers`.
- Any other change of `move`, `purge`, `retire`, `trace` or `trace-compare`; the formats of the mapping file
  and of `trace --json`.
- Scanning a folder outside the project, or moving a read-only requirement on Windows.
- The version pull request and its release notes.

## Evidence

Tests go in the existing files (`tests/test_okfreq_move.py`, `tests/test_okfreq_purge.py`,
`tests/test_okfreq_cli.py`, `tests/test_okfreq.py`) with their requirement markers. "Unchanged" means every
file of the project compared byte for byte.

- **C1**: with a `source_dirs` entry that is an absolute path outside the project, `move` and `purge` print the
  warning once in the preview and once with `--yes`, for `test_dirs` too. The path of that folder is in
  no file that the run wrote. Without such an entry, both reports are those of the base.
- **C2**: with `id_pattern: '(?i)(swrs|strs)-[a-z0-9-]+-\d+'`, a marker `@tests_req` with the old ID in lower case and
  `#S1` gets the new ID and keeps its fragment and the other bytes. The move exits 0 with its trace check
  passed. A mention in lower case in a document and one in a requirement body are listed with file and
  line, and not changed.
- **C3**: in the same project, a marker that exactly names another requirement whose ID differs only by case
  is not rewritten. A real loss of evidence, injected, still rolls the move back. With a case-sensitive
  pattern, output and files are those of the base.
- **C4**: with the same pattern, `okfreq purge` lists a marker and a mention in another case, exits as the base
  does, and changes neither. With the default pattern, its report is that of the base.
- **C5**: a move from a scope with `follows` to one without prints the `W008` in the preview and with `--yes`,
  and `okfreq validate` after the move gives the same finding, apart from how the path is shown. No line
  is printed for: a target scope that follows a standard, a source scope that already followed none, a
  retired requirement, and a requirement without `known_deviation`.
- **C6**: for each unusual place of section 4, one case with a link to a moved file and one with a relative
  link of a moved file: either the path is computed again and leads to an existing file, or the line is
  in the list with its file and line. No case is neither. The test says which places are rewritten.
- **C7**: `test_prose_that_looks_like_a_link_is_not_one` and
  `test_every_kind_of_link_of_a_moved_file_is_computed_again` pass unchanged, and a move with nothing to
  check prints no `Link definitions` line.
- **C8**: the lists of section 5 (one middle item, two in a row, the last one, with and without a comment) give
  the exact expected text in LF, CRLF and CR, load as YAML with the IDs that stay, and hold no line with
  only a comma. The existing cases of `_LISTS` pass unchanged.
- **C9**: the pull request gives the profile and the times before and after of section 6, for the preview and for
  `--yes`. The reports, the files written and the refusals are those of the base on that bundle.
  `test_many_retired_requirements_read_each_file_as_often_as_one` passes.
- **C10**: host matrix, read-only requirement: `test_a_read_only_moved_requirement` passes unchanged on Windows
  (CI job `cross-platform`: refused, nothing changed) and on Linux (CI job `preflight`: moved). The
  shipped `okfreq-cli.md` states this limit.
- **C11**: the shipped `okfreq-cli.md`, `okfreq-configuration.md` and `operations.md`, read at the head under test,
  describe each new line of output and no longer say that every unusual definition is left alone.
- **C12**: every test of the base passes; a test whose expected text changes is named in the pull request with the
  section above that asks for it.
- **C13**: `just preflight` is green on Linux and Windows, the amended requirements are linked to their source and
  tests, and the generated diffs are reviewed.
