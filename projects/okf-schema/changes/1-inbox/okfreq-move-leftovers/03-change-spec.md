# okfreq: fix the small gaps of move, purge and validate

Project: okf-schema. Destination: running batch batch-04. The release itself is out of scope.
Base: `origin/main` at `6d01bc2` (0.22.0) or later. Line numbers below are those of `6d01bc2`.

## Goal

The first versions of `okfreq move` and `okfreq purge` left known gaps, and three other commands
have small faults of the same kind. After this change:

- no command ends with a Python traceback for a missing `config.yml`, an empty `scopes:` or a
  temporary folder that cannot be removed;
- an error is never counted as a warning because of the first letter of its path;
- `move` and `purge` say what they did not see or could not rewrite;
- `config-merge` never writes a configuration that the next command refuses;
- a purge leaves tidy lists, and is faster on a large bundle if a contained fix exists.

## Decisions

From `02-answers.md`:

1. Every point of `intake/request.md` is in scope.
2. **Drive W:** a finding is a warning by its code (`W` and digits, then a separator), never by its
   first letter. One shared function serves the four places.
3. **No `config.yml`:** every command that needs it says so in one line that names the expected file,
   with the exit code of the other configuration errors. No traceback.
4. **Empty `scopes:`:** `unknown scope`, as for any scope that is not there. Purge and the other
   readers of `scopes` are checked.
5. **Temporary folder:** a removal that fails never hides the result of the command; a warning names
   the folder left.
6. **Folder given as an absolute path outside the project:** `move` and `purge` show the existing scan
   warning in the preview and in the result. No path is written into a requirement.
7. **Case-insensitive `markers.id_pattern`:** an ID that the trace scan recognises as a marker is
   rewritten with the new ID; any other mention in another case is listed with the citations left to
   the user.
8. The preview of `move` announces each `W008` that the move would add.
9. The reference page says that a read-only requirement cannot be moved on Windows.
10. **Reference-link definitions in an unusual place:** the path is computed again where the parser can
    locate the definition safely; what remains is listed by the command, not only documented.
11. **`config-merge`** refuses a wrong value of the source before it writes, for every setting the
    loader checks, not only `wording`.
12. **Purge, leading commas:** no line with only a comma is left.
13. **Purge, slow:** profile it on a generated bundle of about 1,300 requirements, half retired. Fix the
    main cost if the change stays contained, and give the times before and after. No promised figure.
14. No exit code changes for a case that works today.

Read in the code for this specification:

- The other configuration errors are `RequirementError`, which the command group turns into exit code
  **1**. Decision 3 therefore means exit code 1.
- `purge` already refuses an empty `scopes:` properly (`_scope_name`, and
  `test_an_empty_scopes_key_is_refused_without_a_traceback`).

## What changes

### 1. Warnings are recognised by their code

Four places test `startswith("W")`: `src/okf_schema/okfreq/cli.py` lines 361 (`validate`), 408
(`_run_validation`, used by `lint`) and 826 (`status`), and `src/okf_schema/okfreq/core.py` line 3968
(`report`).

- `core.py` gains one function beside `is_info_finding`, for example `is_warning_finding`, that matches
  `W`, digits and a space at the start of the finding. The four places call it.
- An error whose path starts with `W` is an error: it is printed as `Error: ...`, counted in `errors`,
  and gives exit code 1. Two forms exist today: the absolute path of a bundle on a real drive `W:`,
  and, on every system, the project-relative path of a marker finding of `_scenario_evidence`, such as
  `Web/tests/test_x.py:3: @accepts_req ...`.
- Such a bundle exits 0 today although it has an error. Its exit code becomes 1. This is the fault being
  fixed, not a case that works.

### 2. A missing `config.yml`

`load_config` (`core.py`) raises `RequirementError` when `<root>/config.yml` does not exist. The message is
one line that names the file, in the style of the existing `missing requirement schema: PATH`:

```text
Error: missing configuration: C:\project\docs\.agents\requirements\config.yml
```

- It goes to standard error, with exit code 1 and nothing on standard output, `validate --json`
  included, as for the other configuration errors.
- Commands that end with a traceback today, checked on a folder without a bundle: `validate`, `lint`,
  `trace`, `status`, `scope`, `update-coverage`, `generate-report`, `move`, `purge`, `new strs`,
  `new swrs`, `config-merge` and `import`.
- `archive`, `retire` and `supersede` read the configuration only once the requirement is found. They get
  the same line there, before anything is written. An unknown ID keeps its present message.
- `index`, `search` and `graph` do not read the configuration and exit 0 today. They do not change
  (decision 14).
- From Python, `load_config` raises `RequirementError` instead of `FileNotFoundError`; its docstring
  says so.

### 3. An empty `scopes:`

- `okfreq move` (`_allocate_moves` in `src/okf_schema/okfreq/move.py`, line 887) prints
  `unknown scope: NAME; config.yml has: none`, the wording of `purge`, with exit code 1. Today it is a
  `TypeError`.
- `generate-report` writes `source_and_test_directories: null` in the JSON report (`core.py` line 4170),
  which its own schema refuses: it writes `{}`.
- `okfreq scope` prints `{}` instead of `null` (`cli.py` line 852).
- The other readers in `core.py` already test that `scopes` is a mapping. They do not change.
- `config.yml` is not rewritten to fill the empty key.

### 4. The folder of copies

`move` and `purge` share `_all_or_nothing` (`move.py`), which removes the `okfreq-move-*` or
`okfreq-purge-*` folder through `_discard` or `_discard_copies` (`src/okf_schema/okfreq/purge.py`). Today
a failed removal stops `move` with a traceback, on a success as well as after a rollback, and `purge`
says nothing.

- Both commands use one removal: the one of `purge`, which unlocks the folder and tries again.
- When the folder still cannot be removed, the command keeps its result: the same report and exit
  code 0 for a success, the same reason, `Nothing was changed.` and exit code 1 for a failure that was
  rolled back.
- One more line goes to standard error and names the folder:

  ```text
  Warning: the folder of copies could not be removed: FOLDER
  ```

- When files could not be put back, the copies are kept on purpose, as today, without this warning.

### 5. Folders that are not scanned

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

### 6. IDs in another case

This applies to `okfreq move` when `markers.id_pattern` is case-insensitive, that is when it opens with
global flags that include `i`, such as `(?i)swrs-[a-z]+-\d+`. The default pattern has no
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

### 7. `W008` in the preview of a move

A move adds a `W008` when the requirement has a `known_deviation`, is not retired, leaves a scope that
follows a standard and goes to one that follows none.

- The report of `move` prints each `W008` that `okfreq validate` would give after the move and did not give
  before, with the same text, the new ID and the new file. The file is shown relative to the project,
  like the others in the report.
- The text comes from `_deviation_findings` (`core.py`), not from a copy of the rule.
- A requirement that already has a `W008` in its old scope adds none, and is not announced.
- It is an announcement: the exit code and the move do not change.

### 8. Reference definitions in an unusual place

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

### 9. `config-merge` and `import`

Both commands call `merge_config` (`core.py`), which writes without checking the result. Today a wrong
`wording` or `missing_markers` is copied when the destination does not have the key.

- Before the write, the merged configuration goes through every check that `load_config` makes: `tiers`
  beside `levels`, two marker kinds with one keyword, `retired_ids`, `strs_test_coverage_mode`,
  `missing_markers` and `wording`. One function holds these checks and both callers use it, so a
  setting checked later is covered too.
- The merged configuration is checked, not the source alone. A source that holds only a `wording` block
  may name a tier that only the destination has, and that merge must keep working.
- On a wrong value: exit code 1, `config.yml` unchanged byte for byte, and one line that names the source
  and gives the message of the loader:

  ```text
  Error: SOURCE: unsupported missing_markers: loud; expected one of: warning, error
  ```

- A wrong value of the source that is **not** copied, because the destination has its own value, stays a
  reported conflict with exit code 0, as today (decision 14).

### 10. Leading commas after a purge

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

### 11. Speed of a purge

- Profile `okfreq purge` without and with `--yes` on the bundle that `_large(tmp_path, 672)` of
  `tests/test_okfreq_purge.py` generates: 1,336 requirements, 672 retired. The request measured about
  15 s and 25 s on Windows.
- Fix the main cost when the change stays contained: no new dependency, no change of output, of refusals
  or of the all-or-nothing order.
- The pull request gives the profile in short, and the times before and after on the same machine, for the
  preview and for `--yes`. When no contained fix exists, it says so with the profile, and the code stays.

### 12. Documentation, skills and requirements

- `docs/source/reference/okfreq-cli.md`:
  - "Move a requirement": the new lines of the report, IDs in another case, the paragraph **Limit** on
    reference definitions (now only what is listed), the warning about the folder of copies, and in
    "Limits": on Windows, a read-only requirement cannot be moved, because Windows does not delete a
    read-only file; the move fails with `Nothing was changed.`; remove the attribute first;
  - "Purge retired requirements": the two warnings;
  - the message for a missing `config.yml`, with the commands concerned.
- `docs/source/reference/okfreq-configuration.md`: "Merging configuration" (wrong values refused before the
  write), and the paragraph on absolute paths (`move` and `purge` show the warning).
- `skills/okfreq/references/operations.md`: the same facts for an agent, in "Move a requirement" (its
  paragraph "Check by hand" now starts from the list that the command prints), in the purge procedure
  and in the line on `config-merge`.
- Requirements, amended in place, no new ID:
  - `SwRS-OKFSCHEMA-OKFREQ-022`: another case (S1), what the preview adds (S3), empty `scopes:` (S4), the
    folder of copies (S5);
  - `SwRS-OKFSCHEMA-OKFREQ-025`: the scan warning (S1), the list layout (S2), the folder of copies (S4);
  - `SwRS-OKFSCHEMA-OKFREQ-006`: a new scenario S3, refuse a wrong value before writing;
  - `SwRS-OKFSCHEMA-OKFREQ-005`: a new scenario S8, warnings by code and a missing `config.yml`.

  `requirements/tiers/log.md` gets its entry, and generated fields and indexes are refreshed.
- `docs/source/explanation/project-feature-coverage.md`: the rows of these requirements, where the text
  changes.
- Reviewed, with no change expected: the shared guideline and the scaffold in `src/okf_schema/data/` (no
  rule changes), and `examples/okfreq-examples/` (no new outcome). The pull request gives the reason for
  each surface left as it is.

## Out of scope

- Any other change of `move`, `purge`, `retire`, `trace` or `trace-compare`; the formats of the mapping file
  and of `trace --json`.
- Scanning a folder outside the project, or moving a read-only requirement on Windows.
- `index`, `search` and `graph` without a `config.yml`.
- Settings that only `validate` or a later command checks, such as `follows`, `owner_email` or
  `generated_fields`: `config-merge` still copies them.
- A finding with a code in `okf-schema validate`, which already classifies by code.
- The version pull request and its release notes.

## Evidence

Tests go in the existing files (`tests/test_okfreq_move.py`, `tests/test_okfreq_purge.py`,
`tests/test_okfreq_cli.py`, `tests/test_okfreq.py`) with their requirement markers. "Unchanged" means every
file of the project compared byte for byte.

- **C1**: the shared function says warning for `W005 config.yml: ...` and `W17 a.yaml: ...`, and not for
  `W:\bundle\tiers\a.md: missing title`, `Web/tests/test_x.py:3: ...` or `I1 ...`. A search of
  `src/okf_schema/okfreq/` finds no `startswith("W")` left.
- **C2**: with a finding that starts with `W:\`, injected where no such drive exists, `validate`, `validate
  --json`, `lint`, `status` and the JSON report each count one error; `validate` and `lint` exit 1.
- **C3**: on every system, a project in mode `linked-swrs-and-acceptance-paths` with a marker without its
  fragment in `Web/tests/` makes `okfreq validate` exit 1 and print the finding as an error.
- **C4**: each command that ended with a traceback (section 2), run on a folder without `config.yml`, exits 1
  with the one line that names the file, an empty standard output, and nothing created. `archive`,
  `retire` and `supersede` on an existing requirement without `config.yml` do the same.
- **C5**: `index`, `search` and `graph` on that folder give the output and the exit code 0 of the base.
- **C6**: with an empty `scopes:`, `okfreq move ID --scope export` exits 1 with
  `unknown scope: export; config.yml has: none`, the project is unchanged, and the existing purge test
  passes. `okfreq scope` prints `{}`, and the JSON report is valid against the schema that
  `generate-report` writes beside it.
- **C7**: host matrix, folder of copies that cannot be removed, for `move` and for `purge`:
  - Linux (CI job `preflight`): the folder has no permission left when it is removed: it is unlocked and
    removed, without a warning;
  - every system, removal that fails each time (injected): a success exits 0 with its full report, a
    rolled-back failure exits 1 with its reason and `Nothing was changed.`; both name the folder in one
    warning on standard error, without a traceback.
- **C8**: with a `source_dirs` entry that is an absolute path outside the project, `move` and `purge` print the
  warning once in the preview and once with `--yes`, for `test_dirs` too. The path of that folder is in
  no file that the run wrote. Without such an entry, both reports are those of the base.
- **C9**: with `id_pattern: '(?i)swrs-[a-z-]+-\d+'`, a marker `@tests_req` with the old ID in lower case and
  `#S1` gets the new ID and keeps its fragment and the other bytes. The move exits 0 with its trace check
  passed. A mention in lower case in a document and one in a requirement body are listed with file and
  line, and not changed.
- **C10**: in the same project, a marker that exactly names another requirement whose ID differs only by case
  is not rewritten. A real loss of evidence, injected, still rolls the move back. With a case-sensitive
  pattern, output and files are those of the base.
- **C10b**: with the same pattern, `okfreq purge` lists a marker and a mention in another case, exits as the base
  does, and changes neither. With the default pattern, its report is that of the base.
- **C11**: a move from a scope with `follows` to one without prints the `W008` in the preview and with `--yes`,
  and `okfreq validate` after the move gives the same finding, apart from how the path is shown. No line
  is printed for: a target scope that follows a standard, a source scope that already followed none, a
  retired requirement, and a requirement without `known_deviation`.
- **C12**: for each unusual place of section 8, one case with a link to a moved file and one with a relative
  link of a moved file: either the path is computed again and leads to an existing file, or the line is
  in the list with its file and line. No case is neither. The test says which places are rewritten.
- **C13**: `test_prose_that_looks_like_a_link_is_not_one` and
  `test_every_kind_of_link_of_a_moved_file_is_computed_again` pass unchanged, and a move with nothing to
  check prints no `Link definitions` line.
- **C14**: for `config-merge` and `import`, a wrong value of each setting of section 9 that would be copied is
  refused with exit code 1, the source and the setting named, and `config.yml` unchanged. At least a
  wrong `wording` rule, a wrong `wording` level, and a wrong `missing_markers`.
- **C15**: these merges give the exit code and the `config.yml` of the base: a `wording` block that names a tier
  of the destination only, a wrong value that conflicts with a value of the destination, and unknown
  keys.
- **C16**: the lists of section 10 (one middle item, two in a row, the last one, with and without a comment) give
  the exact expected text in LF, CRLF and CR, load as YAML with the IDs that stay, and hold no line with
  only a comma. The existing cases of `_LISTS` pass unchanged.
- **C17**: the pull request gives the profile and the times before and after of section 11, for the preview and for
  `--yes`. The reports, the files written and the refusals are those of the base on that bundle.
  `test_many_retired_requirements_read_each_file_as_often_as_one` passes.
- **C18**: host matrix, read-only requirement: `test_a_read_only_moved_requirement` passes unchanged on Windows
  (CI job `cross-platform`: refused, nothing changed) and on Linux (CI job `preflight`: moved). The
  shipped `okfreq-cli.md` states this limit.
- **C19**: the shipped `okfreq-cli.md`, `okfreq-configuration.md` and `operations.md`, read at the head under test,
  describe each new line of output and no longer say that every unusual definition is left alone.
- **C20**: every test of the base passes; a test whose expected text changes is named in the pull request with the
  section above that asks for it.
- **C21**: `just preflight` is green on Linux and Windows, the amended requirements are linked to their source and
  tests, and the generated diffs are reviewed.
