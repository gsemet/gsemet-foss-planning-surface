# Unreadable files and impossible dates give an error, not a traceback

## Goal

A `.md` file that is not valid UTF-8, or a frontmatter date that does not exist such as `2026-13-45`,
stops the tools today with a Python traceback. The user gets instead one error that names the file and
says what to correct, and the other files are still handled.

No command changes a file it could not read. OKF 0.3 §4 asks for UTF-8 files, so the error follows the
format.

The change ships as one pull request, after CR-134 (`validate-unreadable-root-index`).

## Baseline

- Code: `main` at 72b6d18 (0.22.0). Every behaviour called "today" was run on it, for each command of
  the three CLIs, on copies of a bundle with one broken file.
- The same runs on CR-134's work in progress give the same results, except the root `index.md` with an
  impossible date, which CR-134 handles (`W25`).
- "Impossible value" below means any frontmatter value on which the YAML parser raises `ValueError`:
  the date `2026-13-45`, the time `2026-01-01T25:00:00`. A quoted `"2026-13-45"` is a text and is not one.

## Decisions kept from the answers

1. A `.md` file that is not valid UTF-8 gives `E1` on that file, with the file and the line or byte, and
   says to save it as UTF-8. The other files are still checked.
2. A concept with an impossible date gives `E1`, as for invalid YAML, with the line when the parser
   gives it.
3. Both hold in every command that reads the files of a bundle. No traceback in any of them. Each
   command of `okf-schema` and `okfkb` treats such a file as it treats invalid YAML today, with the same exit
   code, and prints the `E1`. No command that exits 0 today starts to fail.
4. No command rewrites a file it could not read: `lint`, `index` and `update` leave its bytes.
5. The root `index.md` with an impossible date stays `W25` (CR-134). A root `index.md`, another
   `index.md` or a `log.md` that is not UTF-8 gives an error here.
6. Schema and configuration files with the same two faults give one clear line, where the change is
   small. The list is below.
7. No other encoding is guessed or converted. A UTF-8 byte order mark keeps its present behaviour.
8. The change lands after CR-134, which changes `validator.py` and the same documentation.

## The messages

The messages fix the content; the coder may adjust the wording, not drop a part.

| Case | `E1` message |
|---|---|
| Not UTF-8 | `File '<path>' is not valid UTF-8 (line <n>, byte 0x<hh>), so nothing in it was read. Fix: save the file as UTF-8.` |
| Impossible value | `File '<path>' has frontmatter that cannot be read: <problem of the parser>. Fix: correct the value.` |

- `<n>` is the line of the first byte that cannot be decoded, counted from 1.
- The parser gives no line for a date, only `month must be in 1..12`. The message then has no line.
- The `E1` message of invalid YAML does not change.
- `E1` is the only finding on a file that is not UTF-8. A file with an impossible value gets the
  findings that the same file gets today with invalid YAML.
- A UTF-16 file, such as one written by `>` in Windows PowerShell 5.1, is a file that is not UTF-8.
- An impossible date in the frontmatter of a `log.md` or of a nested `index.md` keeps `E3` alone:
  `validate` already gives it, and `lint`, which has a traceback today, gives it too.

## What changes: `okf-schema` and `okfkb`

"UTF-8" is a concept that is not valid UTF-8, "date" one with an impossible value. `TB` is a traceback,
with exit 1. The new lines go to standard error, so standard output keeps its form (`--format json`
included).

| Command | Invalid YAML today | UTF-8 today | Date today | After, both cases |
|---|---|---|---|---|
| `okf-schema validate`, `validate-md` | `E1`, 1 | TB | TB | `E1`, 1 |
| `okf-schema lint` | `E1`, 0 | TB, other files already written | TB | `E1`, the others linted, 0 |
| `okf-schema lint --check`, `--diff` | `E1`, by the pending changes | TB | TB | `E1`, by the pending changes, nothing written |
| `okf-schema list` | listed by file name, 0 | **left out in silence, 0** | TB | `E1`, listed by file name, 0 |
| `okf-schema index` | entry by file name, 0 | **entry removed in silence, 0** | TB | `E1`, entry by file name, 0 |
| `okf-schema stats` | counted, 0 | TB | TB | `E1`, counted as a concept, 0 |
| `okf-schema backlinks` | 0 | **left out in silence, 0** | TB | `E1`, the links that can be read, 0 |
| `okf-schema trust`, on that file | `trust: unverified`, 0 | one `Error:` line, 2 | TB | UTF-8: unchanged. Date: `E1` and `trust: unverified`, 0 |
| `okf-schema show` | the stored bytes, 0 | the stored bytes, 0 | the stored bytes, 0 | unchanged |
| `okfkb validate` | `E1`, 1 | TB | TB | `E1`, 1 |
| `okfkb update`, `--check`, `--diff` | `E1`, by the pending changes | TB | TB | `E1`, the others updated, by the pending changes |
| `okfkb search`, `read`, `query` | in the results, 0 | **left out in silence, 0** | `Error: month must be in 1..12`, no file named, 1 | `E1`, the results of the others, 0 |
| `okfkb get`, on that file | its content, 0 | `No node matches id`, 1 | `Error: month must be in 1..12`, 1 | `E1`, no content, 1 |

- `okf-schema kb …` runs the same commands as `okfkb`.
- `show` is the one command of the answers' list that does not change: it prints the stored bytes, does
  not parse them and has no traceback. This is its documented contract (`SwRS-OKFSCHEMA-CORE-005` S5).
- `trust`, `show` and `okfkb get` concern one document. They say nothing of another unreadable file.
- `okf-schema new`, `okf-schema init`, `okfkb new-finding`, `okfkb init` and `install-skills` read no `.md` file
  of the bundle: unchanged.
- In the bold cells the exit code stays 0: the `E1` on standard error replaces the silence.

### `index.md` and `log.md` that are not UTF-8

- `validate`, `lint`, `okfkb validate` and `okfkb update` have a traceback today. After: `E1` on the
  file, the others handled, with the exit code of an `E1` in that command: 1 for the two `validate`, the
  usual one for `lint` and `update`.
- `index` and `okfkb update` have a traceback on such an `index.md`, after writing other indexes. After:
  that index is counted as `skipped`, the others are maintained, with the `E1` and the usual exit code.
- `index` on such a `log.md`, and `list`, `stats`, `backlinks`, `search`, `read`, `query` and `get`, do not read
  the content of these files: unchanged.
- `validate-md` gives `E1` on such a file when it is one of its inputs. With `--bundle-root`, a root index
  that is not UTF-8 and is not an input gives no finding, as today.

### What the other files keep

- A file that is not UTF-8 counts as a concept, as a file with invalid YAML does today
  (`is_concept_file`). Its entry stays in the index, and the links to it stay in `links`.
- Its entry then has the title made from the file name and no description. The next `index` after the
  correction restores both.
- Its own links cannot be known. `lint` and `okfkb update` recompute `backlinks` and `derives_to` of the
  other files without it, and the next run after the correction restores them. It is the same with invalid YAML today.

## What changes: `okfreq`

- **A requirement document under `tiers/`.** Every command that loads the requirements stops today on
  invalid YAML with one `Error:` line that names the file, exit 1, and writes nothing. The two cases
  give the same refusal in place of the traceback. The line holds the cause: not UTF-8 with the line, or
  the parser's problem. As today, it stops at the first such file.
  Commands: `new strs`, `new swrs`, `validate`, `lint`, `index`, `search`, `trace`, `move`, `purge`, `status`,
  `update-coverage`, `graph`, `generate-report`, `archive`, `retire`, `supersede`, with their options.
- **An `index.md` or `log.md` under `tiers/` that is not UTF-8.** `validate`, `lint`, `lint --check`, `lint --diff`,
  `status` and `generate-report` have a traceback. After: one `Error:` line with `E1` and the file, exit 1,
  nothing written. This is what `docs/source/reference/okfreq-cli.md` already says of a bundle that cannot
  be read.
- **`retire` with a `log.md` that is not UTF-8.** Today it deletes the requirement and writes `config.yml`,
  then has a traceback in `_log_retirement`. After: it reads the log first and refuses with one `Error:`
  line, exit 1, nothing changed.
- **`move` and `purge`** keep the bytes of such a log as they are: unchanged.
- **`in-file FILE`** on a file that is not UTF-8: one `Error:` line, exit 1.
- **`init --force`** with an installed guideline that is not UTF-8: one `Error:` line, exit 1, the
  guideline left as it is.
- `scope`, `import`, `config-merge` and `trace-compare` read no `.md` file of the bundle.

## What changes: schemas and configuration

All of these are small and are in scope:

| File | Today, not UTF-8 or impossible value | After |
|---|---|---|
| `_schema/*.schema.{json,json5,yaml,yml}` | traceback in `validate`, `validate-md`, `lint`, `index`, `okfkb validate`, `okfkb update` and the `okfreq` commands that load schemas | what a schema with a syntax error does today: `W17` with the cause, and the exit code of that case. `okfreq` keeps its line `missing requirement schema … (W17 …)` |
| `_schema/Base.schema.yaml` of a KB | traceback in `okfkb validate` and `update`, for invalid YAML too | `W17`, the derivations are not computed and `derives_to` is left as written |
| A schema reached by a file `$ref` | traceback when it is not a `*.schema.*` file (read in `_resolve_ref`, not run) | ignored, as one with a syntax error is today |
| `requirements/config.yml` | traceback in every command that loads it | `Error: invalid configuration: <path>` with the cause, exit 1 |
| The file given to `okfreq import` or `config-merge` | traceback | the same line with that file, exit 1 |

- `index` prints no schema finding today, for a syntax error either. It then works without that schema and
  stays silent; `validate` gives the `W17`.
- With such a schema, `validate` goes from a traceback with exit 1 to `W17` with exit 0, or 1 with `--strict`.
  `docs/source/reference/validation-codes.md` already says this of a schema file that cannot be read.

## Where in the code

One reading rule, used by all, instead of one `except` per command:

- `src/okf_schema/_internal/yaml.py`: `parse_yaml` and `load_frontmatter` return `None` on `ValueError`, as on
  `YAMLError`. `_load_round_trip` in `formatter.py` and the reader in `projection.py` (line 418) do the same.
  The special cases that CR-134 adds for the root `index.md` in `bundle_version`, `_validate_document` and
  `lint_bundle` are then removed where they have no more use.
- One internal helper decodes a `.md` file and gives the text, or the line and byte that failed. One internal
  function gives the `E1` findings of a bundle's unreadable files, for the commands that do not run
  `validate_bundle`. The text of `E1` is written once.
- Readers to pass through it: `validator.py` (`validate_concept`, `validate_index`, `validate_log`,
  `validate_bundle`, `validate_markdown_files`), `formatter.py` (`format_file`, `format_bundle`, `lint_bundle`),
  `api.py` (`list_bundle`, `index_bundle`, `rewrite_superseded_links`, `search_bundle`, backlinks,
  `stats_bundle`), `_internal/utils.py` (`is_concept_file`, `get_concept_info`, `build_link_graph`),
  `projection.py` (line 355), `okfkb/derivations.py`, `okfkb/navigate.py`, `okfreq/core.py`
  (`load_requirements`, `_log_retirement`, the guideline, `lifecycle_values`, `_schema_hint`),
  `okfreq/navigation.py`, `okfreq/cli.py` (`in_file`).
- Schemas: `_load_schema_file` and `_resolve_ref` in `validator.py`, `supports_derivation_graph` in
  `okfkb/derivations.py`. Configuration: `load_config` and `merge_config` in `okfreq/core.py`.
- Python API: the functions on a whole bundle no longer raise `UnicodeDecodeError` or `ValueError` for these
  files, and return the results of the others. `format_bundle` and `lint_bundle` give the file as not
  changed. `show_bundle` keeps `UnicodeDecodeError`, which is documented. Docstrings say it with
  `versionchanged`.

## Documentation, skills and requirements

- `docs/source/reference/validation-codes.md`: `E1` gets the two new causes, with an example, the fix and the
  exit code by command. Its title covers a file that cannot be read. `W17` names the two causes. "Validation
  Scope" says that `E1` also applies to `index.md` and `log.md`.
- `docs/source/reference/cli.md`: "Exit codes" (a file that cannot be read, in the commands of the table)
  and the sections of `list`, `index`, `stats`, `backlinks`, `lint`. The `trust` table: an impossible value gives
  `trust: unverified`, like invalid YAML.
- `docs/source/reference/kb-commands.md`, `docs/source/reference/okfreq-cli.md`, `docs/source/reference/api.md`
  and `docs/source/how-to/validate-standalone-files.md` (the `E1` row): the same facts for their commands.
- `docs/spec/okf-schema.md`: rule 5 of the frontmatter and the `E1` row of "Findings", with one `invalid`
  example of an impossible date. A file that is not UTF-8 cannot be shown in a Markdown example: a test
  covers it. `docs/spec/okf-kb.md` where it states what `okfkb` prints or fails on.
- `docs/source/reference/okf-schema-vs-spec.md`: `E1` stays in "Follow OKF 0.3"; §4 also covers UTF-8.
- Skills: the `E1` and `W17` rows and the command table of `skills/okf-schema/SKILL.md`, `skills/okfkb/SKILL.md`,
  `skills/okfreq/references/operations.md`. An agent is told to save the file as UTF-8, and not to rewrite it
  from a guess of its encoding.
- Scaffold: `src/okf_schema/data/` changes only where it describes `E1`.
- Requirements: a new scenario in `SwRS-OKFSCHEMA-CORE-001` (`E1`, two causes), `CORE-003` (lint leaves the
  bytes), `CORE-004` (index), `CORE-005` (list, stats, backlinks), `SwRS-OKFSCHEMA-OKFKB-004` and
  `SwRS-OKFSCHEMA-OKFREQ-014`; `CORE-008` names the two causes of `W17`. Tests carry the markers with the
  fragment, `okfreq update-coverage` refreshes the generated fields, and `requirements/tiers/log.md` gets an
  entry.
- `docs/source/explanation/project-feature-coverage.md`: the row of the findings.
- `examples/` does not change: broken files stay in disposable test bundles.
- Release notes are written by the version pull request, not here.

## Out of scope

- Any guess or conversion of an encoding, and any repair by `lint`, `index` or `update`.
- The output and exit code of every command for invalid YAML in a `.md` file, and the message of that `E1`.
- The exit code of a schema file with a syntax error, and a schema finding in `index`.
- Files read by `okfreq trace-compare`, which already accepts UTF-16, and the source files scanned for
  markers, whose bytes that are not UTF-8 are already ignored.
- The other findings of CR-134 (`W25` to `W28`).

## Evidence

Each check runs the real commands on files written by the test, in a disposable bundle. The broken inputs
are prepared texts, because no shipped file may hold them; C13 is their pair on the shipped files. "No
traceback" means that the command ends by its own exit, with no exception.

- **C1**: `okf-schema validate` on a bundle with one concept that is not UTF-8, one with `2026-13-45`, and one
  valid concept that has a warning. It prints one `E1` for each of the first two, with the path, the cause and
  the fix, and the warning of the third. Exit 1. The line number is right for a bad byte in the
  frontmatter and for one in the body.
- **C2**: the same for a UTF-16 file and for the time `2026-01-01T25:00:00`. A quoted `"2026-13-45"` gives no
  `E1`.
- **C3**: a root `index.md`, a nested `index.md` and a `log.md` that are not UTF-8 each give one `E1` in
  `validate`, `lint`, `okfkb validate` and `okfkb update`; the two `validate` exit 1. A root `index.md` with an impossible date still
  gives `W25` and no `E1`. The same date in a `log.md` or a nested `index.md` gives `E3` in `validate` and
  `lint`.
- **C4**: each row of the table of `okf-schema` and `okfkb` commands holds, for the two cases: output on each
  stream, exit code, no traceback. The exit code is that of the same file with invalid YAML, except for `okfkb get`
  and `trust` as the table says. `--format json` output still parses.
- **C5**: after `lint`, `index` and `okfkb update`, and their `--check` and `--diff` forms, the unreadable file has the
  same bytes, for a concept, an `index.md` and a `log.md`. The other files are linted and indexed;
  with `--check` and `--diff` of `lint` nothing is written.
- **C6**: after `index`, the entry of a concept that is not UTF-8 is still in the index of its folder. After
  the file is saved as UTF-8, `index` and `lint` restore its title, its description and the `backlinks` of the
  files it links to.
- **C7**: each `okfreq` command of the list, on a requirement with each of the two faults: one `Error:` line
  with the file and the cause, exit 1, no traceback, no file changed.
- **C8**: `okfreq validate`, `lint`, `lint --check`, `lint --diff`, `status` and `generate-report` with an `index.md` or a
  `log.md` that is not UTF-8: one `Error:` line, exit 1, no file written. `retire` with such a log leaves the
  requirement, `config.yml` and the log as they were.
- **C9**: `okfreq in-file` and `init --force` on a file that is not UTF-8: one `Error:` line, exit 1, the file
  unchanged.
- **C10**: each row of the table of schemas and configuration, for the two faults and for the four schema
  extensions where the fault can exist. The exit code is that of the same file with a syntax error.
- **C11**: what does not change: `show` prints the stored bytes with exit 0, `trust` keeps its line and exit 2
  on a file that is not UTF-8, a file with a byte order mark gives the findings of the base, and invalid YAML
  gives the output and exit code of the base in every command.
- **C12**: `validate_bundle`, `list_bundle`, `index_bundle`, `lint_bundle`, `format_bundle`, `stats_bundle`,
  `search_bundle` and `update_bundle` raise nothing on such a bundle. `show_bundle` still raises
  `UnicodeDecodeError`.
- **C13**: `requirements/tiers` and the bundles of `examples/`, read at the head under test, give no `E1`.
- **C14**: documentation. `tests/test_public_specs.py` passes with the new `invalid` example, and the pages and
  skills listed above give the exit codes that C4, C7 and C10 observe.
- **C15**: `just preflight` passes, `okfreq lint requirements --check --check-links --project-root .` and
  `okfreq update-coverage requirements --check` included. CI is green on Linux and Windows.
