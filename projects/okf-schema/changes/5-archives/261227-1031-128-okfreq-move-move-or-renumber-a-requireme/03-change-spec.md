# okfreq move: move a requirement to another scope

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later, with CR-125 (`trace-compare`) landed. This change
depends on CR-125 and lands before `bulk-purge`.

CR-125, "okfreq: before/after trace check under a mapping", defines the mapping format and the
check, in its sections "The mapping file" and "`okfreq trace-compare`". They are used as they are,
not defined again. No question is left open.

## Goal

A project that reorganises its scopes can move a requirement, or many at once, with one command.
The requirement gets a new ID in the new scope and stays the same requirement: same UUID, same
text, same approval. Everything that okfreq reads follows it: relations, citations in requirement
files, markers in code and tests. The command then proves that no trace evidence was lost, and
leaves a file that says which old ID became which new one.

Today the only way is `okfreq new` plus `okfreq supersede`. Because the ID holds the scope, every
move leaves a retired file behind. In the bundle behind the request, 58 % of 1,336 requirement
files are retired. That project used a script of its own; its restructure is done, and nothing
here migrates it.

## Decisions

From `02-answers.md`:

1. **Approval (move-Q1, user).** Moving an approved requirement changes its number, not its text:
   `approved_by` and `approved_at` stay unchanged. The log names the old and the new ID.
2. **Old ID (move-Q2, user).** Nothing stays at the old ID but its trace: the old file goes, the old
   ID is added to `retired_ids` and is never reused, and the old -> new mapping is written to a file.
   There is no forwarding requirement.
3. **Another owner (user).** An approved requirement that gets another owner by moving is moved, and
   its approval kept. The preview and the log entry name the former and the new owner.
4. **Two modes.** One requirement, `okfreq move <ID> --scope <scope>`, and a bulk mode from a file.
   The file gives old ID -> target scope; okfreq gives the numbers.
5. **Identity.** The UUID is kept. New IDs follow the numbering of `okfreq new`.
6. **Already there.** A requirement whose ID already has the prefix and the token of the target scope
   is refused. When its ID does not have them, because the `id_token` changed or the `scope` field was
   edited by hand, it gets a new number.
7. **Rewritten.** Relation fields, citations in requirement bodies and in free frontmatter text, and
   markers in the configured source and test directories, with their `#S<n>` fragments kept.
   `external_id` and `external_url` are left alone. A relative `superseded_by` is rewritten in the `/`
   form.
8. **Not rewritten.** The history in `tiers/log.md` is never rewritten; an entry is appended. IDs
   found elsewhere in the project (docs, scripts) are listed, not changed.
9. **Approved requirements that cite a moved one.** The preview marks those edited for that reason,
   and the log names them.
10. **Preview by default.** Files are written only with `--yes`.
11. **All or nothing.** A failure leaves the bundle and the sources as they were, or says exactly
    what to restore.
12. **Check.** After writing, the check of `trace-compare` runs and must find nothing lost.
13. **The only way.** The shared guideline and the gardening skill, which say never to renumber,
    name this command as the only way.
14. **Mapping file.** The one format of `trace-compare`, `move` and `bulk-purge`: JSON or YAML, old ID
    -> new ID. Each run writes a new file, `<bundle>/mappings/move-<date>-<n>.yml`, or another place
    given by `--mapping FILE`. `bulk-purge` follows the same rule.
15. **Unusable bulk file.** Exit 2, with messages of its own.

Technical consequences, chosen here:

- The command moves a requirement of any lifecycle, and keeps that lifecycle.
- An approved requirement that only cites a moved one is edited too. Decision 1 applies to it in the
  same way: its ID references change, its approval does not.
- For decision 9, a citation is authored: a relation field, free frontmatter text or the body. A
  requirement where only generated content changes (`derived_by`, `supersedes`, the Links section) is
  listed without the mark. `bulk-purge` counts citations in the same way.
- An approved requirement cannot go to a scope where its tier is not lockable: `okfreq validate`
  would reject it there, and decision 1 forbids dropping the approval. The move is refused.
- The target scope must be in `config.yml`. `okfreq new` accepts an unknown name; here a typing
  error would create a scope, so it is refused.
- Generated coverage, `default_owner_email` and indexes are refreshed by the usual commands, as after
  `okfreq retire`. The output says which to run. Relations and Links sections are correct at once.

## What changes

### 1. The command

```console
okfreq move ID --scope SCOPE [--mapping FILE] [--path PATH] [--yes]
okfreq move --from FILE [--mapping FILE] [--path PATH] [--yes]
```

- The code is a new module, `src/okf_schema/okfreq/move.py`, that separates building the plan (reads
  only) from applying it. The command in `src/okf_schema/okfreq/cli.py` stays thin.
- `ID` with `--scope`, or `--from` alone. Any other combination is a usage error (exit 2).
- The scope is matched without regard to case, as in `okfreq new`.
- Exit 0 for a preview and for a completed move, 1 for a refusal or a failure, 2 for a usage error or
  an unusable `--from` file.
- `archive`, `supersede` and `retire` stop with an error when `--yes` is missing. `move` prints its
  preview and exits 0 instead, as decision 10 asks.

**The bulk file.** One flat mapping, requirement ID -> name of the target scope:

```yaml
SwRS-DEMO-CORE-004: export
SwRS-DEMO-CORE-007: export
SwRS-DEMO-EXPORT-002: core
```

A name in `.json` is read as JSON, any other name as YAML. Encodings and the search for an ID
written twice are those of the mapping reader of CR-125. The messages are not: see section 4.

**New ID.** It is `<tier prefix>-<scope token>-<number>`, with the tier unchanged. The number comes from
`_next_number`, over existing IDs, `retired_ids` and the IDs already given in the same run, in the
order of the file. The part of `create_requirement` that resolves the scope, its `id_token`, the
number and the folder becomes a shared function, so that `new` and `move` cannot differ.

### 2. What a move writes

| Where | Change |
|---|---|
| Moved requirement | New file `<tier folder>/<scope folder>/<new ID>.md`; old file removed. `id` and `scope` change. UUID, lifecycle, approval, `owner_email`, scenarios, unknown fields, comments and text stay. |
| Relation fields of every requirement | `derives_from`, `depends_on`, `relates_to`, `replaced_by`, `derived_by`, `supersedes`: old ID -> new ID. |
| `superseded_by` | It holds a path. A path to a moved file becomes the new path. In a moved file, a relative path is rewritten too, whatever it targets, because it is read from the folder of the file. Both are written in the `/` form, as `okfreq supersede` does. |
| Free frontmatter text of every requirement | Each whole old ID becomes the new one, in `description`, `exemption_reason` or a custom field. `external_id` and `external_url` stay. |
| Requirement bodies | Each whole old ID becomes the new one, its own body and code blocks included; `#S<n>` stays. |
| Links in requirement bodies | A link to a moved file points to its new path. In a moved file, every relative link is computed again from the new folder, whatever it targets. So is a relative path in a field that the project's own schema resolves from the document. |
| Generated Links section | Projected again in every requirement the move touches. |
| Markers | In the files `marker_scan` reads, each marker line naming an old ID gets the new one, for the three configured keywords. |
| `config.yml` | Old IDs added to `retired_ids`, as `okfreq retire` does: comments and layout stay. |
| `tiers/log.md` | One entry per moved requirement, under today's heading. |
| Mapping file | Old ID -> new ID, for the requirements of this run. |

- **Whole IDs only.** `SwRS-A-001` is not found in `SwRS-A-0010`. All replacements happen at once, so
  a new ID is never replaced in turn.
- **Web addresses** (`https://...`) that contain an old ID are not changed; they are listed.
- **Markers.** The pattern is the one of `marker_scan`, shared and not copied. A marker with the verb
  that a folder does not count (a `@tests_req` in a source folder) is rewritten too. The second ID
  of a comment that lists several is not a marker: it is listed (section 3).
- **Source and test files keep every other byte**: line endings, mixed ones included, a byte order mark,
  characters that are not UTF-8, and the file mode. `_atomic_write` does not do this: it makes line
  endings uniform and creates a new file with the mode of a temporary file. These files need a
  write of their own. A symbolic link stays a link; a file that resolves outside the project is
  refused.
- **Mapping file.** `<date>` is today as `YYYY-MM-DD`, the date of the log heading. `<n>` is the first
  free number of the day, from 1. The folder `mappings/` is created next to `config.yml`, never under
  `tiers/`, and is committed with the move. `--mapping FILE` writes there instead, as JSON for a name
  in `.json` and as YAML otherwise, and refuses an existing file.
- **Log entry**, with the title and both scopes:

  ```markdown
  - Moved SwRS-DEMO-CORE-004 (Export rows) from scope core to export; it is now
    SwRS-DEMO-EXPORT-001, approval kept. Its owner was alice@example.org and is now
    bob@example.org. Also edited, approval kept: SwRS-DEMO-CORE-006. The old number is never reused.
  ```

  - "approval kept" is there only for an approved requirement.
  - The sentence on the owner is there only for an approved requirement whose owner changes.
  - "Also edited" names the approved requirements that cite this one and are not moved themselves.

  The code that places an entry in the log (`_log_retirement`) is shared with `retire`.
- **Owner.** It is the requirement's `owner_email`, else the default that `owner_policy` gives for its
  tier and scope. A requirement with its own `owner_email` never changes owner by moving. When one
  side has none, the text says `no owner`.

### 3. The preview and the result

Without `--yes`, the command writes nothing and prints:

```text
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

- The line `owner:` follows the rule of the log entry: only for an approved requirement whose owner
  changes.
- `(approved, approval kept)` marks an approved requirement that cites a moved one (decision 9).
- With `--yes`, the same report without its last line, then:

  ```text
  Moved 1 requirement. Trace check: OK: 41 requirements before, 41 after, 1 mapped; files, marker counts and scenario fragments are the same.
  Mapping: requirements/mappings/move-2026-12-26-1.yml
  Run okfreq update-coverage and okfreq lint to refresh generated fields and indexes.
  ```

- The preview names the IDs that `--yes` gives if nothing changes in between. `--yes` builds the
  plan again from the files.
- **Cited elsewhere** covers the project folder only (`project_path`), even when it is a subfolder of a
  larger repository. With git, these are the files that git tracks or does not ignore. Without git,
  every file outside `.git`, `.venv`, `node_modules` and `__pycache__`. "Without git" is every case
  where git cannot list the files of the project: no repository, no `git` program, or a `git` that
  fails. It is not an error.
- Binary files are skipped. Each line gives the file, the line number and the old ID, sorted. The
  list is complete, never cut.
- It includes IDs in sources and tests that are not markers, authored text of an `index.md`, and
  other settings of `config.yml` such as `report_example`. It leaves out what the move itself
  handles, `retired_ids`, the generated index blocks, the files of `<bundle>/mappings/`, the files
  given to `--from` and `--mapping`, and `tiers/log.md`.
- When entries of `tiers/log.md` link to a file that moves, one line says so: `tiers/log.md keeps N
  links to the old files; okfreq validate reports them as W2 warnings.`

### 4. Refusals

Checked before anything is written, in the preview too. All problems of a file are printed together,
then exit 1.

| Case | Message |
|---|---|
| Unknown ID | `unknown requirement: ID` |
| Unknown scope | `unknown scope: NAME; config.yml has: core, export` |
| Already in the target scope (decision 6) | `ID is already in scope NAME.` |
| Approved, target not lockable | `ID is approved, and tier TIER cannot be approved in scope NAME (approval_lock is false). Ask the owner to allow it in config.yml, or keep the requirement where it is.` |
| New ID does not match `markers.id_pattern` | `NEW does not match markers.id_pattern: its markers would not be read.` |
| A marker already names the new ID | `NEW is already named by markers in FILE, FILE: correct them first.` |
| Target file exists | `requirement ID collision: NEW`, as `okfreq new` |
| A file to change resolves outside the project | `FILE leaves the project; it is not changed.` |
| `--mapping` names an existing file | `FILE already exists; choose another name.` |
| Empty `--from` file, or `{}` | `FILE names no requirement to move.` |

**Unusable `--from` file**: exit 2, one `Error:` line on standard error, nothing on standard output, no
traceback, with and without `--yes`.

| Case | Message |
|---|---|
| Unreadable JSON or YAML | `FILE cannot be read as JSON: DETAIL` (or `as YAML`) |
| Wrong shape | `FILE is not a mapping of requirement ID to scope.` |
| Value that is not a text, `null` included | `FILE: ID must map to the name of one scope.` |
| Key that is not a text | `FILE: the ID KEY must be a text; put it in quotes.` |
| ID written twice | `FILE: ID is there twice.` |

- `_HelpGroup.invoke` turns every `RequirementError` into exit 1. These errors must leave with 2.
- A missing file is Click's own usage error, whose exit code is already 2.
- Errors that `okfreq` already gives for a broken bundle, a link that leaves the bundle or an
  unsupported `id_policy` are unchanged, with their exit codes.

### 5. All or nothing

- The whole plan is built before the first write.
- Before writing, a copy of every file to change or remove goes to a temporary folder outside the
  project (`okfreq-move-*` in the system's temporary folder). It is removed at the end when the
  project is whole.
- `retired_ids` is written first, so that no number becomes free. The Links sections are projected once
  the new files are there, because the projection reads the target's title from the disk.
- **Check.** `marker_scan` runs before and after, and the comparison of `trace-compare` is called in
  memory with the mapping of this run. Any difference is a failure.
- `trace-compare` accepts an old ID that is still in the bundle with no marker left. `move` does not: the
  check also fails when an old ID is still a requirement, with `OLD is still a requirement of the
  bundle.`
- **On a failure**, an interruption with Ctrl-C included, every file gets its former content back, and
  created files and folders are removed. The message gives the reason, then `Nothing was changed.`
  With a failed check, the lines of the check are the reason.
- **When a file cannot be put back**, the others are, the copy is kept, and the message lists each such
  file: `Restore PROJECT-FILE from COPY`, or `Delete PROJECT-FILE` for a created one.
- **Limit, stated in the docs:** a process killed from outside restores nothing and prints nothing. The
  copy stays in the temporary folder, and version control is the other way back.

### 6. Documentation

- `docs/source/reference/okfreq-cli.md`: a section "Move a requirement" with both modes, the bulk file,
  the preview, what is rewritten and what is only listed, the owner, the refusals, the exit codes,
  the failure behaviour and the limits. Its line "it never renumbers existing documents" changes.
- `docs/source/reference/okfreq-configuration.md`: the rows `id_policy` and `retired_ids`, and
  `mappings/` in the tree of the bundle.
- `docs/source/reference/okfreq-frontmatter.md`: the row `id`, and that a move keeps the approval.
- `docs/source/explanation/okfreq-choices.md`: "Only `okfreq retire` deletes" gains the case of a move,
  with the reason there is no forwarding requirement.
- `docs/source/how-to/okfreq-build-requirement-base.md` and
  `docs/source/tutorials/okfreq-traceability.md`: their sentences on stable IDs name the command.
- `docs/source/explanation/project-feature-coverage.md`: one row.
- `docs/spec/okf-rec.md` (sections "Layout" and "Identity", table "Workflow", conformance checklist,
  reasons) and `docs/source/specifications/okf-rec.md`: an ID changes only through `okfreq move`, which
  keeps the `uuid`; an old ID is never reused. Both layouts gain `mappings/`: written by okfreq when
  requirements move, committed, never under `tiers/`, not created by `okfreq init`.
- `README.md` is reviewed; the change summary says why it changed or not. `CHANGELOG.md` is not
  edited by hand.

### 7. Shared guideline and skills

- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`, section "Identities": never
  change an ID by hand; `okfreq move` is the only way, on the user's request; preview first, then
  `--yes`, then `okfreq update-coverage` and `okfreq lint`; correct the listed citations; commit the
  mapping file. In "Lifecycle and approval": a move keeps `approved_by` and `approved_at`, and names a
  change of owner. The two installed copies (`requirements/guidelines/`,
  `examples/okfreq-examples/requirements/guidelines/`) are regenerated, never edited.
- `skills/okfreq-gardening/SKILL.md`: "Never renumber existing IDs" becomes never by hand, only with
  `okfreq move`. The description of the bundle root names `mappings/`. Phase 6b names the command for a
  requirement in the wrong scope, once the user has approved the proposed mapping.
- `skills/okfreq/SKILL.md`: guardrail 3, in the same way, with a route to the procedure. Its tree shows
  what `okfreq init` creates and does not change.
- `skills/okfreq/references/operations.md`: the full procedure, both modes, what is only listed, the
  refusals and the recovery, complete without the documentation site. What the bundle root owns
  gains `mappings/`.
- The rule on scenario IDs (`S<n>`, never reused or renumbered) stays as it is everywhere.
- `DEFAULT_CONFIG` and the shipped schemas do not change.

### 8. Requirements, example, tests

- One new SwRS in scope `okfreq`, made with `okfreq new swrs`, `proposed`, derived from
  `StRS-OKFSCHEMA-OKFREQ-001`, with scenarios for the single move, the bulk move, the preview, the
  refusals and the failure. `SwRS-OKFSCHEMA-OKFREQ-002` (allocation) and
  `SwRS-OKFSCHEMA-OKFREQ-011` (retired IDs) are amended where a moved ID now counts.
- `tests/test_okfreq_move.py` is added to `test_dirs` of the scope `okfreq` in
  `requirements/config.yml`. Generated fields, indexes and `requirements/tiers/log.md` follow.
- `examples/okfreq-examples/showcase.py` gains one outcome, `move_requirement`: preview, move with
  markers, trace check, refused reuse of the old number. `tests/test_examples.py` counts the
  outcomes and `examples/okfreq-examples/README.md` lists them.
- No requirement of this repository is moved.

## Out of scope

- Changing the tier of a requirement, merging or splitting requirements, choosing a number by hand.
- Moving source or test files, or renumbering scenarios.
- Deleting retired requirements (`bulk-purge`), and any change to `trace-compare` or its format.
- Changing docs, scripts or any other file that is only listed; an option to do it.
- Creating, renaming or removing a scope in `config.yml`; changing an owner or a lock.
- A forwarding requirement, a redirect in the HTML report, and an undo command.
- Studio's repository and the release.

## Evidence

New tests go in `tests/test_okfreq_move.py`, with their requirement markers, except where a file is
named. "Unchanged" means that every file of the project is compared byte for byte.

- **C1**: `okfreq move ID --scope SCOPE` without `--yes` prints the report of section 3, with its exact
  text for one prepared project, exits 0, and the project is unchanged.
- **C2**: with `--yes`, the old file is gone and the new one is in the folder of the scope. The two
  differ only by `id`, `scope`, the old ID, relative links and paths, and the Links section; the UUID,
  an unknown field and a YAML comment are the same.
- **C3**: moving an approved requirement leaves `approved_by`, `approved_at` and the lifecycle as they
  were, and `okfreq validate` accepts it. The log entry names both IDs and says "approval kept".
  Another approved requirement that cites it keeps its approval too.
- **C4**: each relation field has its own case: `derives_from`, `depends_on`, `relates_to`,
  `replaced_by`, `derived_by`, `supersedes`, and `superseded_by` with its path. A moved requirement with
  a relative `superseded_by` to a file that did not move gets the `/` form, and `okfreq validate`
  accepts it.
- **C5**: in bodies, a plain ID, an ID with `#S2`, an ID in a code block, a relative link and a `/` link to
  the moved file are rewritten. In the moved file, a relative link to a file that did not move still
  reaches it, and so does a relative path in a custom field that the schema resolves from the
  document. `SwRS-A-0010` is untouched when `SwRS-A-001` moves, and so is a web address.
- **C6**: markers of the three verbs, repeated ones and `#S<n>` ones, follow, with default and with
  custom keywords. `okfreq trace --json` before and after, compared by the command `okfreq
  trace-compare` with the mapping file the move wrote, exits 0.
- **C7**: the bulk mode moves several requirements that cite one another, from two scopes and in both
  directions, with numbers in the order of the file. One bad entry among good ones leaves the
  project unchanged, and two bad entries are both named.
- **C8**: the number follows the highest used or retired one of the target scope. After the move, the
  old ID is in `retired_ids`, with the comments of `config.yml` kept, and `okfreq new` in the old scope
  does not give it again.
- **C9**: the mapping file is read by the mapping reader of `trace-compare` and holds exactly the moves
  of this run. Its place is `<bundle>/mappings/move-<date>-1.yml`, then `-2` for a second move on the
  same day. `--mapping FILE` writes there and not in `mappings/`, in JSON for a `.json` name.
- **C10**: `tiers/log.md` keeps its former lines byte for byte and gains the entry, with today's heading
  there already, absent, and with no log file.
- **C11**: an ID in a doc, a script, a docstring, the second place of a marker comment, an authored
  index text and `report_example` is listed with its file and line, and is not changed. An ignored
  file is not listed in a git project. The three cases without git (no repository, no `git` program, a
  `git` that fails) give the same list for the same files, and exit 0. For a project in a subfolder of
  a repository, a file outside the project folder is not listed.
- **C12**: each line of the first table of section 4 has its own case, with the exact message, exit 1
  and an unchanged project, with and without `--yes`.
- **C13**: a write that fails at each step in turn (settings, new file, other requirement, source, log,
  mapping file, removal), a failed trace check, an old ID that is still a requirement after writing,
  and a Ctrl-C each leave the project unchanged and say so, with no temporary file left.
- **C14**: when a file cannot be put back either, the message names it and its copy, the copy holds the
  former content, and every other file is restored.
- **C15**: host matrix, what a source file keeps:
  - Windows (CI job `cross-platform`) and Linux (CI job `preflight`): LF, CRLF and mixed line endings,
    a byte order mark, and a byte that is not UTF-8 are kept.
  - Linux only: the executable bit is kept.
  - Linux, and Windows where the host allows symbolic links: a linked source file stays a link.
- **C16**: after a move, `okfreq update-coverage` and `okfreq lint`, the commands `okfreq validate`,
  `okfreq update-coverage --check` and `okfreq lint --check` exit 0. The only new finding is `W2` for
  links in the log history.
- **C17**: on a disposable copy of this repository at the head under test, `SwRS-OKFSCHEMA-CORE-010` is
  moved to `okfreq`. It has markers before the move (at `5bfe42a`, 2 `@implements_req` in 2 files and
  26 `@tests_req` in 4). After it, each of them names the new ID, in the same files and in the same
  number, with the same fragments; none names the old ID any more; and the trace check is OK. The row
  of `docs/source/explanation/project-feature-coverage.md` that cites the old ID is listed. The
  repository itself is unchanged.
- **C18**: a search of the shipped guideline, the skills and the files of section 6, at the head under
  test, finds no text that forbids changing the ID of a requirement without naming `okfreq move`. The
  rule on scenario IDs is still there, word for word, in each file that had it. The tests of the
  shipped files (`tests/test_public_specs.py`, `tests/test_skill_resources.py`,
  `tests/test_shipped_files.py`) pass.
- **C19**: the installed skills (`okfreq install-skills`) give both modes, the refusals and the recovery
  without a link to `docs/` or `src/`.
- **C20**: `just refresh-okfreq-examples` and the showcase run, with the outcome `move_requirement`; a
  second run leaves no diff.
- **C21**: the tests of `okfreq new` and `okfreq retire` that exist at the base pass unchanged, since
  allocation, `retired_ids` and the log are now shared code.
- **C22**: `just preflight` is green with the new SwRS linked to its source and its tests, and the diffs
  it generates are reviewed.
- **C23**: a requirement whose `scope` field was edited by hand, and one whose scope has a new `id_token`,
  get a new number when moved to the scope they name. An old ID in `description`, in
  `exemption_reason` and in a custom field is rewritten; in `external_id` and `external_url` it is not.
- **C24**: an approved requirement moved to a scope with another default owner keeps its approval, and
  the preview and the log entry name both owners. No owner is named when the requirement has its own
  `owner_email`, when the owner is the same, or when it is not approved. `no owner` is printed when
  one side has none.
- **C25**: an approved requirement that cites a moved one, in a relation field, free text or the body, is
  marked in the preview and named in the log entry. It is not when only its generated content
  changes, when it is not approved, or when it is moved in the same run.
- **C26**: each line of the table of the unusable `--from` file has its own case, in JSON and in YAML
  where both can hold it, with the exact message, exit 2, an empty standard output, no traceback and
  an unchanged project.
- **C27**: `mappings/` is in the layouts of `docs/spec/okf-rec.md`,
  `docs/source/specifications/okf-rec.md` and `docs/source/reference/okfreq-configuration.md`, and in
  what the bundle root owns in `skills/okfreq-gardening/SKILL.md` and
  `skills/okfreq/references/operations.md`, read at the head under test. `okfreq validate` and `okfreq
  lint --check` accept a bundle that has this folder.
