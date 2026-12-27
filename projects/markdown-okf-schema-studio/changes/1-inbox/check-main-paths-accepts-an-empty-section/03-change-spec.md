# The Main paths check refuses a use case path with no steps

## Goal

`just requirements-lint` fails when a use case (StRS) declares a path and gives it no steps, and names the use case and the path. Today it passes.

The product does not change: nothing under `src/` is edited.

## Today

Measured on `origin/main` `1b846272`: 108 StRS declare 184 paths. Three paths have no steps, and the lint passes.

| Path | State | Who writes its steps |
| --- | --- | --- |
| `StRS-MDOKFSTUDIO-MYST-001` S1 | "Main paths" is empty | CR-710 (`strs-walks-myst`) |
| `StRS-MDOKFSTUDIO-MDEXT-001` S1 | "Main paths" is empty | CR-714 (`strs-walks-markdown-extensions`) |
| `StRS-MDOKFSTUDIO-WORK-009` S1 | A heading, then a paragraph with no numbered state and no SwRS | This change, if the owner agrees (Q1) |

The other 181 paths pass the rule below as they are.

## Order

This change merges after CR-710 and CR-714. Before them, the new check fails on `main`. It does not write the text of their two StRS.

## What changes

### 1. `scripts/check_main_paths.py`

For each entry of a StRS's `scenarios:`, the "Main paths" section must hold a `#### Path <id>:` heading with, before the next `#### ` heading or the end of the section:

- at least one numbered state (`1. ...`), and
- at least one step: an indented bullet that starts with a SwRS id. An `Option` bullet is not a step, as `requirements/guidelines/project.guidelines.md` already says.

Otherwise the check reports one problem per path, in the existing format, and exits 1:

```text
<path>:<line>: path S1 has no steps in Main paths
```

`<line>` is the line of the path's heading; without one, the line of `### Main paths`; without a section, line 1. The same message covers every case: no section, empty section, no heading for the path, heading without a state or without a step.

The checks of the cited SwRS, the exit codes and the last line on success do not change. A StRS with no `scenarios:` is treated as today. The text at the top of the script states the new rule.

### 2. `test/build/test_check_main_paths.py`

The helpers can declare `scenarios:`. New tests cover the cases of C1 to C3. The existing tests stay as they are.

### 3. `StRS-MDOKFSTUDIO-WORK-009`, path S1 (waits for Q1)

The paragraph under `#### Path S1: Open Studio at a line` is replaced by the text below. It says what SwRS WORK-049 and WORK-047 already say, in the order that the walk test of this path follows (`test/walks/workspace.test.ts`). The id, the title and the test markers do not change. This StRS is `proposed`, so no approval has to be renewed.

```markdown
1. A Markdown file shows in a text editor, with the caret on a line
   - SwRS-MDOKFSTUDIO-WORK-049: the reader runs Open in Studio at This Line and a Studio tab opens in the same group, with the line revealed and marked; the text tab stays
   - Option SwRS-MDOKFSTUDIO-WORK-049 (boundary): a Studio tab of the file already open in another group is revealed and given the line, and no second tab opens
2. The Studio tab shows the line
   - SwRS-MDOKFSTUDIO-WORK-047: the reader follows a link to another Markdown file and the Studio tab that shows it is given the line or the anchor of the target
3. The Studio tab of the other file shows the target
```

### 4. Documentation

- `requirements/guidelines/project.guidelines.md`, "Main paths of a StRS": the last item says that the script verifies "the cited SwRS only". It now also verifies that every declared path has a numbered state and a step.
- `docs/how-we-test.md`, the item on `scripts/check_main_paths.py`: the same addition.
- `justfile`, the comment of `requirements-lint`: "the Main paths citations" becomes "the Main paths steps and citations".
- `just requirements-update`, its generated files, and a dated entry in `requirements/tiers/log.md`.

## Out of scope

- The steps of MYST-001 and MDEXT-001.
- Other checks of the section: a heading that no `scenarios:` entry declares, a title that differs between the two, the order of the states, their wording. None of the first two exists on `main` today.
- The Requirements viewer and its own parser.

## Evidence

- **C1**: tests show that a declared path fails with no section, with an empty section, with no heading for it, and with a heading followed by a paragraph only. Each checks the message, the path id and the line, and that `main` returns 1.
- **C2**: tests show that numbered states without a step fail, that a path with only `Option` bullets fails, and that a StRS with one good path and one path without steps gets one problem, on the second.
- **C3**: tests show that a declared path with a state and a step passes, also with CRLF line ends.
- **C4**: the new check, run on the bundle of `origin/main` `1b846272`, reports exactly the three paths of "Today".
- **C5**: `just requirements-lint` passes on the head under test, rebased on a `main` that holds CR-710 and CR-714.
- **C6**: the use case page of WORK-009 shows the three states of S1, and the walk and the acceptance of S1 are still listed on it.
- **C7**: the existing tests of `test/build/test_check_main_paths.py` pass unedited.

## Questions for the Chief of Staff

- **Q1** (owner): may this change replace the paragraph of `StRS-MDOKFSTUDIO-WORK-009` S1 by the steps of section 3? Recommendation: yes. The new check refuses that path, and the text adds no behaviour. The other way is to accept a paragraph as a path, against the format of the project's guideline, and to leave this one without states or cited SwRS.
