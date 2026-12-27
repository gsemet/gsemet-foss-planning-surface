# okfreq: no traceback, and no error counted as a warning

Project: okf-schema. Destination: running batch batch-04. The release itself is out of scope.
Base: `origin/main` at `6d01bc2` (0.22.0) or later. Line numbers below are those of `6d01bc2`.

## Goal

Some `okfreq` commands end with a Python traceback or count an error as a warning. After this change:

- no command ends with a traceback for a missing `config.yml`, an empty `scopes:` or a temporary
  folder that cannot be removed;
- an error is never counted as a warning because of the first letter of its path;
- `config-merge` never writes a wrong setting that the next command refuses.

## Decisions

From `02-answers.md`:

1. **Drive W:** a finding is a warning by its code (`W` and digits, then a separator), never by its
   first letter. One shared function serves the four places.
2. **No `config.yml`:** every command that needs it says so in one line that names the folder given
   and the places searched, with the exit code of the other configuration errors. No traceback.
3. **Empty `scopes:`:** `unknown scope`, as for any scope that is not there. Purge and the other
   readers of `scopes` are checked.
4. **Temporary folder:** a removal that fails never hides the result of the command; a warning names
   the folder left.
5. **`config-merge`** refuses a wrong value of the source before it writes, for every setting the
    loader checks, not only `wording`.
6. No exit code changes for a case that works today.

Read in the code for this specification:

- The other configuration errors are `RequirementError`, which the command group turns into exit code
  **1**. Decision 2 therefore means exit code 1.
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

The command line looks for `config.yml` in the folder given, then in its `tiers`, `requirements`,
`.agents/requirements` and `.github/requirements` folders (`bundle_path`, `core.py`). When it is in none
of them, one line names the folder given and the places searched. The wording may be adjusted, not the
content:

```text
Error: no config.yml in PROJECT, nor in its requirements, .agents/requirements or .github/requirements folder
```

- The line goes to standard error, with exit code 1 and nothing on standard output, `validate --json`
  included, as for the other configuration errors.
- Commands that end with a traceback today, checked on a folder without a bundle: `validate`, `lint`,
  `trace`, `status`, `scope`, `update-coverage`, `generate-report`, `move`, `purge`, `new strs`,
  `new swrs`, `config-merge` and `import`.
- `archive`, `retire` and `supersede` read the configuration only once the requirement is found. They get
  the same line there, before anything is written. An unknown ID keeps its present message.
- `index`, `search` and `graph` do not read the configuration and exit 0 today. They do not change
  (decision 6).
- From Python, `load_config` raises `RequirementError`, which names the file it was asked for, instead of
  `FileNotFoundError`; its docstring says so.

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

### 5. `config-merge` and `import`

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
  reported conflict with exit code 0, as today (decision 6).

### 6. Documentation, skills and requirements

- `docs/source/reference/okfreq-cli.md`: the message for a missing `config.yml`, with the commands concerned;
  the warning about the folder of copies, in "Move a requirement" and "Purge retired requirements".
- `docs/source/reference/okfreq-configuration.md`: "Merging configuration" (wrong values refused before the
  write).
- `skills/okfreq/references/operations.md`: the same facts for an agent.
- Requirements, amended in place, no new ID:
  - `SwRS-OKFSCHEMA-OKFREQ-022`: empty `scopes:` (S4), the folder of copies (S5);
  - `SwRS-OKFSCHEMA-OKFREQ-025`: the folder of copies (S4);
  - `SwRS-OKFSCHEMA-OKFREQ-006`: a new scenario S3, refuse a wrong value before writing;
  - `SwRS-OKFSCHEMA-OKFREQ-005`: a new scenario S8, warnings by code and a missing `config.yml`.

  `requirements/tiers/log.md` gets its entry, and generated fields and indexes are refreshed.
- `docs/source/explanation/project-feature-coverage.md`: the rows of these requirements, where the text
  changes.
- The pull request gives the reason for each surface left as it is, and names for the release notes: an
  error under a folder whose name starts with `W` is no longer counted as a warning, so such a
  project now fails.

## Out of scope

- What `move` and `purge` report or rewrite, and the speed of a purge: change request
  `okfreq-move-purge-report-gaps`.
- `index`, `search` and `graph` without a `config.yml`.
- Settings that only `validate` or a later command checks, such as `follows` or `owner_email`:
  `config-merge` still copies them.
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
  with the one line of section 2, which names the folder given, an empty standard output, and nothing created. `archive`,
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
- **C8**: for `config-merge` and `import`, a wrong value that would be copied is refused with exit code 1, the
  source and the setting named, and `config.yml` unchanged: a wrong `wording` rule, a wrong `wording`
  level and a wrong `missing_markers`. The other settings of section 5 always conflict with a default
  or are refused already, so no case is built for them.
- **C9**: these merges give the exit code and the `config.yml` of the base: a `wording` block that names a tier
  of the destination only, a wrong value that conflicts with a value of the destination, and unknown
  keys.
- **C10**: the shipped `okfreq-cli.md`, `okfreq-configuration.md` and `operations.md`, read at the head under test,
  describe each new line of output.
- **C11**: every test of the base passes; a test whose expected text changes is named in the pull request with the
  section above that asks for it.
- **C12**: `just preflight` is green on Linux and Windows, the amended requirements are linked to their source and
  tests, and the generated diffs are reviewed.
