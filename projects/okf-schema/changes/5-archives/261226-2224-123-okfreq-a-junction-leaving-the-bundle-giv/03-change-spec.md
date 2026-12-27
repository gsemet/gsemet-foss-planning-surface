# fix(okfreq): refuse a junction that leaves the bundle, with exit 2

Code described: `origin/main` 5bfe42a (0.21.0).
Decisions: `02-answers.md`. Short name: `junction-refusal`. Destination: running batch batch-03.

Parts marked **(proposed, Q1)** to **(proposed, Q4)** follow the recommended answer to an open
question at the end. They are not decided yet.

## Goal

A directory junction under `tiers/` that points outside the bundle must give the same clear refusal
as in `okf-schema`: "Concept path is outside the bundle", exit code 2. Today every okfreq command
that loads the requirements fails with exit 1 and "missing or invalid mapping frontmatter", which
blames a file the project does not own. After this change, all these commands refuse any directory
link that leaves the bundle, and read nothing behind it.

## The situation today

`load_requirements` (`src/okf_schema/okfreq/core.py`) lists the files with
`tiers_path(root).glob("**/*.md")`. This glob enters a Windows junction, but not a symbolic link to
a directory. okf-schema's boundary check runs much later, in `_okf_findings`, and only for the
commands that call `validate_requirements`.

| Link to a folder outside `tiers/` | `validate`, `lint` | `status`, `generate-report` | `index`, `trace`, `update-coverage` |
|---|---|---|---|
| Junction | 1, frontmatter error | 1, frontmatter error | 1, frontmatter error |
| Symbolic link | 2, refusal | 0, counted as an error | 0, link ignored |

The junction row was checked by the Chief of Staff on Windows with Python 3.12, and with 3.13 for
`validate` only. The symbolic link row is what the current tests and code say.

## Decisions

| Decision of `02-answers.md` | Where |
|---|---|
| Every okfreq command that reads `tiers/` gives the refusal, exit 2, for a junction or any other directory link that leaves the bundle, before it reads anything behind it. | Sections 1 and 2 |
| Reuse okf-schema's existing check rather than a second one. | Section 1 |
| A link that stays inside the bundle keeps today's behaviour. | Section 1 |
| The baseline is `origin/main` 5bfe42a; nothing here migrates Studio; the release is out of scope. | Header, Out of scope |

For directory links, the first decision replaces two earlier ones: okf-03-Q24 ("okfreq still loads
`tiers/` as today") and the exit code 0 of `status` and `generate-report`. Tests and documents that
state the old behaviour change with it (sections 3 and 4).

## What changes

### 1. The check: `src/okf_schema/okfreq/core.py`

`load_requirements` calls `ensure_self_contained(tiers_path(root))`, from
`src/okf_schema/_internal/utils.py`, before it lists or opens any file. That is the check
`okf-schema` uses. It compares real paths, so it sees junctions and symbolic links alike, covers
`_schema/`, and never opens a target.

- The glob that follows stays as it is. It must not be replaced by `collect_markdown_files`, which
  does not enter a linked directory: that would change what happens with a junction whose target is
  inside the bundle.
- `ensure_self_contained` itself does not change. `tiers/` may still be reached through a link.
- In a legacy flat bundle (no `tiers/` folder), the folder checked is the one `tiers_path` returns,
  as in `_okf_findings` today.
- **(proposed, Q4)** `load_requirements` lets `BundleBoundaryError` through. So do the functions
  that call it: `validate_requirements`, `report`, `graph`, `marker_scan`, `update_coverage`,
  `create_requirement` and the others. Their docstrings gain the `Raises:` entry and a
  `versionchanged` note where the behaviour changes.

`validate_requirements` no longer reaches the `except BundleBoundaryError` of `_okf_findings`. The
coder removes what becomes dead code (that branch, `is_boundary_finding`, `_error_exit_code`) or
keeps what is still used.

### 2. The commands: `src/okf_schema/okfreq/cli.py`

These 14 commands load the requirements and give the refusal:

`validate`, `lint`, `index`, `search`, `trace`, `status`, `graph`, `update-coverage`,
`generate-report`, `new strs`, `new swrs`, `archive`, `retire`, `supersede`.

- The refusal is handled once, in `_HelpGroup.invoke`, beside `RequirementError`.
- It goes to standard error, with the text `docs/spec/okf-rec.md` gives today for `validate` and
  `lint`. `TIERS` is the `tiers/` folder and `PATH` the link as seen from it:

  ```text
  Error: TIERS: Concept path is outside the bundle: PATH (bundle: TIERS). Copy the content into the bundle, or remove the link.
  ```

- The exit code is 2 whatever the options (`--check`, `--diff` and `--json` included). No traceback
  is printed.
- Nothing is written. `generate-report` with no output option creates `dist/` before it loads the
  requirements today; on a refusal it must not leave that folder behind.
- A requirement that cannot be loaded no longer hides the refusal: with both, the exit code is 2.
- **(proposed, Q2)** `validate` and `lint` print the refusal alone. The other errors appear once the
  link is gone, with exit 1. `validate --json` still prints its JSON object on standard output, with
  the refusal as the only entry of `errors`, empty `warnings` and `infos`, and `requirements: 0`.
- Errors in the command line itself keep their place and exit code: `lint --check --diff` together,
  or `archive`, `retire` and `supersede` without `--yes`.

`init`, `scope`, `import`, `config-merge`, `in-file` and `install-skills` do not load the
requirements and do not change.

**(proposed, Q1)** A symbolic link to a *file* outside the bundle gets the same refusal in the 14
commands, because the reused check does not separate files from directories.

**(proposed, Q3)** A link whose own name starts with a dot, or that sits in a folder whose name
starts with a dot, is not seen by the reused check and keeps today's behaviour.

### 3. Tests

In `tests/test_okfreq_boundary.py`:

- Add a helper that always makes a junction (`mklink /J`), and skips off Windows or when the host
  refuses. `tests/test_okf03_boundary.py` already holds this code inside
  `test_boundary_a_windows_junction_counts_as_a_link`; share it rather than copy it. Its
  `_make_link` is not enough: it makes a junction only when symbolic links are refused.
- Run the 14 commands against both kinds of directory link.
- These tests state the old behaviour and change:
  - `test_okfreq_status_and_generate_report_count_the_refusal_and_keep_their_exit`: exit 2;
  - `test_okfreq_still_loads_requirements_through_a_link_to_the_requirement_folder`: refused;
  - `test_okfreq_a_requirement_that_cannot_be_loaded_gives_1_with_the_link`: exit 2;
  - `test_okfreq_exit_2_wins_over_another_error`: the other error is not printed (Q2);
  - `test_okfreq_a_requirement_file_that_is_a_link_to_the_outside_is_still_loaded`: refused (Q1).

In `tests/test_public_specs.py`, `test_the_okfreq_boundary_rows_of_the_specification_hold` follows
the new table of `docs/spec/okf-rec.md`.

### 4. Documents, skills and requirements

| Surface | File | Change |
|---|---|---|
| Public specification | `docs/spec/okf-rec.md`, "The bundle boundary" | Name the junction beside the symbolic link. One table row for the 14 commands: refuse, exit 2, nothing read or written. Remove the rows that say `status` and `generate-report` exit 0 and that `index` and the API still work. |
| Human docs | `docs/source/reference/okfreq-cli.md` | The `validate` and `lint` rows no longer say that a load error hides the refusal. Add one paragraph on the refusal for the 14 commands. |
| Human docs | `docs/source/reference/okfreq-configuration.md` | Replace "okfreq still loads `tiers/` itself as before". |
| Human docs | `docs/source/reference/validation-codes.md`, "A link that leaves the bundle" | Replace its last sentence on `okfreq validate` and `okfreq lint`. |
| Human docs | `docs/source/reference/okf-schema-vs-spec.md` | Add the okfreq commands to "A link that leaves the bundle stops the command". |
| Human docs | `docs/source/explanation/project-feature-coverage.md` | Update the row "A link leaving the bundle (exit code 2)". |
| Agent skills | `skills/okfreq/references/operations.md` | Exit code 2 applies to the 14 commands, not only `validate` and `lint`. |
| Agent skills | `skills/okf-schema/references/migrate-to-okf-0.3.md` | Same correction in the okfreq steps. |
| Scaffold guidance | `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md` | Same correction. The copies in `requirements/` and `examples/okfreq-examples/` are regenerated by their `just` recipes, never edited. |
| Requirements | `requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-014.md` | Scenario S4: any command that loads the requirements refuses, exit 2, nothing read behind the link, nothing written. ID, UUID and lifecycle unchanged. Add an entry to `requirements/tiers/log.md`. |
| CLI help | Docstrings of `src/okf_schema/okfreq/cli.py` | `validate` states the new rule. |

Examples get no new scenario: making a junction or a symbolic link depends on the host, and the
tests cover it. `CHANGELOG.md` is generated from the commits. The commit message says that
`index`, `search`, `trace`, `graph`, `update-coverage`, `status`, `generate-report` and the commands
that change requirements now exit 2 with a symbolic link where they used to work.

## Out of scope

- The release and its notes.
- Any migration of Studio.
- The commands and the boundary check of `okf-schema` and `okfkb`.
- A link that stays inside the bundle, including the result okfreq gives today for a junction to
  another folder of `tiers/`.
- Links in the source and test folders that `trace` scans.

## Evidence

Host matrix for the link kinds:

| Host | Junction | Symbolic link to a directory |
|---|---|---|
| Windows, Python 3.12 | CI job `cross-platform`, and local | CI, and local when the host allows symbolic links |
| Windows, Python 3.13 | Local run only: CI has no such job | Local, when the host allows them |
| Linux, Python 3.12 and 3.13 | Does not exist | CI job `preflight` |

- **C1**: on Windows with Python 3.12, with a junction `tiers/swrs/ext` to a folder outside the
  bundle that holds a Markdown file with no frontmatter, each of the 14 commands exits 2 and prints
  the message of section 2 with `PATH` = `swrs/ext`. None prints "missing or invalid mapping
  frontmatter" or a traceback.
- **C2**: C1 holds on Windows with Python 3.13, for the 14 commands.
- **C3**: with a symbolic link to a directory instead of a junction, the 14 commands give the same
  message and exit code, on Linux and Windows.
- **C4**: nothing behind the link is read. The outside folder holds a valid requirement and a `.md`
  file that is not valid UTF-8: every command gives the refusal alone, and no output names the ID
  of that requirement.
- **C5**: nothing is written. The files of the bundle and of the outside folder are identical before
  and after each of the 14 commands, and `generate-report` with no option creates no `dist/`.
- **C6**: a junction at `tiers/_schema` that leads outside the bundle is refused in the same way.
- **C7**: with the link and a requirement that has no `id`, `validate` and `lint` exit 2 with the
  refusal. Once the link is removed they exit 1 with "missing or invalid requirement ID".
- **C8**: a junction, and a symbolic link, from `tiers/` to another folder inside `tiers/` give the
  same output and exit code as at 5bfe42a, for `validate`, `index` and `trace`.
- **C9**: a bundle whose root or `tiers/` folder is itself reached through a junction still works:
  `validate` and `index` exit 0.
- **C10**: `validate --json` with the link exits 2 and its standard output is the JSON object of
  section 2 (proposed, Q2).
- **C11**: a symbolic link to a requirement file outside the bundle makes `validate`, `trace` and
  `index` exit 2 with the refusal (proposed, Q1).
- **C12**: `load_requirements` and `validate_requirements` raise `BundleBoundaryError` when a
  directory link leaves the bundle (proposed, Q4).
- **C13**: okfreq has no second boundary check: `load_requirements` calls `ensure_self_contained`,
  and `src/okf_schema/_internal/utils.py` is unchanged.
- **C14**: no file of section 4 still says that `status`, `generate-report`, `index` or the API work
  with such a link. `tests/test_public_specs.py` checks the table of the shipped
  `docs/spec/okf-rec.md`.
- **C15**: `just preflight` passes, and `okfreq lint requirements --check` and
  `okfreq update-coverage requirements --check` are clean.

## Questions for the Chief of Staff

- **Q1. A symbolic link to a file.** The decision names directory links. Today `trace` and `index`
  load a requirement file that is a link to the outside, and a test protects that. The reused check
  refuses file links too.
  Recommended: refuse them as well, with one rule for every link, as in `okf-schema`. The other
  choice, keeping file links loaded, needs a filter on top of the existing check.
- **Q2. Other errors beside the refusal.** With a symbolic link today, `validate` lists the refusal
  among the other errors, and `docs/spec/okf-rec.md` says "alone or beside another error".
  Recommended: print the refusal alone, as `okf-schema validate` does, and keep the JSON object for
  `validate --json` with the refusal as its only error and `requirements: 0`. The other choice needs
  a loader that skips the link and reads the rest.
- **Q3. Names that start with a dot.** The existing check ignores them, but okfreq's loader does
  not: a junction such as `tiers/.ext` would still be entered and give exit 1.
  Recommended: accept this limit and say so in `docs/spec/okf-rec.md`. Making the loader skip dot
  names would silently drop any requirement kept in such a folder.
- **Q4. The Python API.** `validate_requirements` returns the refusal as a finding today, and okfreq
  functions raise `RequirementError` for a bad bundle.
  Recommended: raise the existing `BundleBoundaryError` everywhere, as the `okf-schema` API does. A
  caller that catches only `RequirementError` would then not catch it.
