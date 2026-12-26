# okfreq move: move a requirement to another scope

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later, with `trace-compare` landed. This change depends
on `trace-compare` and lands before `bulk-purge`.

The mapping format and the check are specified in
`../okfreq-before-after-trace-check-under-a-/03-change-spec.md` (called "the trace-compare
specification" below). They are used as they are, not defined again.

Four points are open, at the end: Q1 (input of the bulk mode), Q2 (where the mapping file goes),
Q3 (a requirement already in the target scope) and Q4 (IDs in free frontmatter text). The places
that depend on them say so.

## Goal

A project that reorganises its scopes can move a requirement, or many at once, with one command.
The requirement gets a new ID in the new scope and stays the same requirement: same UUID, same
text, same approval. Everything that okfreq reads follows it: relations, citations in requirement
bodies, markers in code and tests. The command then proves that no trace evidence was lost, and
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
3. **Two modes.** One requirement, `okfreq move <ID> --scope <scope>`, and a bulk mode from a file.
4. **Identity.** The UUID is kept. New IDs follow the numbering of `okfreq new`.
5. **Rewritten.** Relation fields, citations in requirement bodies, and markers in the configured
   source and test directories, with their `#S<n>` fragments kept.
6. **Not rewritten.** The history in `tiers/log.md` is never rewritten; an entry is appended. IDs
   found elsewhere in the project (docs, scripts) are listed, not changed.
7. **Preview by default.** Files are written only with `--yes`.
8. **All or nothing.** A failure leaves the bundle and the sources as they were, or says exactly
   what to restore.
9. **Check.** After writing, the check of `trace-compare` runs and must find nothing lost.
10. **The only way.** The shared guideline and the gardening skill, which say never to renumber,
    name this command as the only way.
11. **Mapping file.** The one format of `trace-compare`, `move` and `bulk-purge`: JSON or YAML, old ID
    -> new ID.

Technical consequences, chosen here:

- The command moves a requirement of any lifecycle, and keeps that lifecycle.
- An approved requirement that only cites a moved one is edited too. Decision 1 applies to it in the
  same way: its ID references change, its approval does not.
- An approved requirement cannot go to a scope where its tier is not lockable: `okfreq validate`
  would reject it there, and decision 1 forbids dropping the approval. The move is refused.
- The target scope must be in `config.yml`. `okfreq new` accepts an unknown name; here a typing
  error would create a scope, so it is refused.
- Generated coverage and indexes are refreshed by the usual commands, as after `okfreq retire`. The
  output says which to run. Relations and Links sections are correct at once.

## What changes

### 1. The command

```console
okfreq move ID --scope SCOPE [--path PATH] [--yes]
okfreq move --from FILE [--path PATH] [--yes]
```

- The code is a new module, `src/okf_schema/okfreq/move.py`, that separates building the plan (reads
  only) from applying it. The command in `src/okf_schema/okfreq/cli.py` stays thin.
- `ID` with `--scope`, or `--from` alone. Any other combination is a usage error (exit 2).
- `--from`: a JSON or YAML file, one entry per requirement to move, read with the rules of the
  mapping reader of `trace-compare` (duplicate keys, encodings). What a value holds: see Q1.
- The scope is matched without regard to case, as in `okfreq new`.
- The option that chooses the mapping file: see Q2.
- Exit 0 for a preview and for a completed move, 1 for a refusal or a failure.
- `archive`, `supersede` and `retire` stop with an error when `--yes` is missing. `move` prints its
  preview and exits 0 instead, as decision 7 asks.

**New ID.** It is `<tier prefix>-<scope token>-<number>`, with the tier unchanged. The number comes from
`_next_number`, over existing IDs, `retired_ids` and the IDs already given in the same run, in the
order of the file. The part of `create_requirement` that resolves the scope, its `id_token`, the
number and the folder becomes a shared function, so that `new` and `move` cannot differ.

### 2. What a move writes

| Where | Change |
|---|---|
| Moved requirement | New file `<tier folder>/<scope folder>/<new ID>.md`; old file removed. `id` and `scope` change. UUID, lifecycle, approval, `owner_email`, scenarios, unknown fields, comments and text stay. |
| Relation fields of every requirement | `derives_from`, `depends_on`, `relates_to`, `replaced_by`, `derived_by`, `supersedes`: old ID -> new ID. `superseded_by` holds a path: it gets the new path, in the `/` form. |
| Requirement bodies | Each whole old ID becomes the new one, its own body and code blocks included; `#S<n>` stays. |
| Links in requirement bodies | A link to a moved file points to its new path. In a moved file, every relative link is computed again from the new folder, whatever it targets. |
| Generated Links section | Projected again in every requirement the move touches. |
| Markers | In the files `marker_scan` reads, each marker line naming an old ID gets the new one, for the three configured keywords. |
| `config.yml` | Old IDs added to `retired_ids`, as `okfreq retire` does: comments and layout stay. |
| `tiers/log.md` | One entry per moved requirement, under today's heading. |
| Mapping file | Old ID -> new ID, for the requirements of this run (place: see Q2). |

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
- **Log entry**, with the title and both scopes; "approval kept" only for an approved requirement:

  ```markdown
  - Moved SwRS-DEMO-CORE-004 (Export rows) from scope core to export; it is now
    SwRS-DEMO-EXPORT-001, approval kept. The old number is never reused.
  ```

  The code that places an entry in the log (`_log_retirement`) is shared with `retire`.

### 3. The preview and the result

Without `--yes`, the command writes nothing and prints:

```text
SwRS-DEMO-CORE-004 -> SwRS-DEMO-EXPORT-001 (scope core -> export, approval kept)
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-004.md
  -> requirements/tiers/swrs/export/SwRS-DEMO-EXPORT-001.md
Requirements that name it: 2
  requirements/tiers/strs/core/StRS-DEMO-CORE-001.md
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-006.md
Markers: 5 in 2 files
  src/export.py: 1
  tests/test_export.py: 4
Cited elsewhere, not changed: 2
  docs/export.md:12: SwRS-DEMO-CORE-004
  requirements/config.yml:31: SwRS-DEMO-CORE-004
Nothing was written. Pass --yes to apply.
```

- With `--yes`, the same report without its last line, then:

  ```text
  Moved 1 requirement. Trace check: OK: 41 requirements before, 41 after, 1 mapped; files, marker counts and scenario fragments are the same.
  Mapping: PATH
  Run okfreq update-coverage and okfreq lint to refresh generated fields and indexes.
  ```

- The preview names the IDs that `--yes` gives if nothing changes in between. `--yes` builds the
  plan again from the files.
- **Cited elsewhere** covers the project folder: the files git tracks or does not ignore, or, without
  git, every file outside `.git`, `.venv`, `node_modules` and `__pycache__`. Binary files are
  skipped. Each line gives the file, the line number and the old ID, sorted. The list is complete,
  never cut.
- It includes IDs in sources and tests that are not markers, authored text of an `index.md`, and
  other settings of `config.yml` such as `report_example`. It leaves out what the move itself
  handles, `retired_ids`, the generated index blocks, mapping files and `tiers/log.md`.
- When entries of `tiers/log.md` link to a file that moves, one line says so: `tiers/log.md keeps N
  links to the old files; okfreq validate reports them as W2 warnings.`

### 4. Refusals

Checked before anything is written, in the preview too. All problems of a file are printed together,
then exit 1.

| Case | Message |
|---|---|
| Unknown ID | `unknown requirement: ID` |
| Unknown scope | `unknown scope: NAME; config.yml has: core, export` |
| Already in the target scope | See Q3 |
| Approved, target not lockable | `ID is approved, and tier TIER cannot be approved in scope NAME (approval_lock is false). Ask the owner to allow it in config.yml, or keep the requirement where it is.` |
| New ID does not match `markers.id_pattern` | `NEW does not match markers.id_pattern: its markers would not be read.` |
| A marker already names the new ID | `NEW is already named by markers in FILE, FILE: correct them first.` |
| Target file exists | `requirement ID collision: NEW`, as `okfreq new` |
| A file to change resolves outside the project | `FILE leaves the project; it is not changed.` |
| Empty `--from` file | `FILE names no requirement to move.` |

Errors that `okfreq` already gives for a broken bundle or an unsupported `id_policy` are unchanged.

### 5. All or nothing

- The whole plan is built before the first write.
- Before writing, a copy of every file to change or remove goes to a temporary folder outside the
  project (`okfreq-move-*` in the system's temporary folder). It is removed at the end when the
  project is whole.
- `retired_ids` is written first, so that no number becomes free. The Links sections are projected once
  the new files are there, because the projection reads the target's title from the disk.
- **Check.** `marker_scan` runs before and after, and the comparison of `trace-compare` is called in
  memory with the mapping of this run. Any difference is a failure.
- **On a failure**, an interruption with Ctrl-C included, every file gets its former content back, and
  created files and folders are removed. The message gives the reason, then `Nothing was changed.`
  With a failed check, the lines of the comparison are the reason.
- **When a file cannot be put back**, the others are, the copy is kept, and the message lists each such
  file: `Restore PROJECT-FILE from COPY`, or `Delete PROJECT-FILE` for a created one.
- **Limit, stated in the docs:** a process killed from outside restores nothing and prints nothing. The
  copy stays in the temporary folder, and version control is the other way back.

### 6. Documentation

- `docs/source/reference/okfreq-cli.md`: a section "Move a requirement" with both modes, the preview,
  what is rewritten and what is only listed, the refusals, the failure behaviour and the limits.
  Its line "it never renumbers existing documents" changes.
- `docs/source/reference/okfreq-configuration.md`: the rows `id_policy` and `retired_ids`.
- `docs/source/reference/okfreq-frontmatter.md`: the row `id`, and that a move keeps the approval.
- `docs/source/explanation/okfreq-choices.md`: "Only `okfreq retire` deletes" gains the case of a move,
  with the reason there is no forwarding requirement.
- `docs/source/how-to/okfreq-build-requirement-base.md` and
  `docs/source/tutorials/okfreq-traceability.md`: their sentences on stable IDs name the command.
- `docs/source/explanation/project-feature-coverage.md`: one row.
- `docs/spec/okf-rec.md` (section "Identity", table "Workflow", conformance checklist, reasons) and
  `docs/source/specifications/okf-rec.md`: an ID changes only through `okfreq move`, which keeps the
  `uuid`; an old ID is never reused.
- `README.md` is reviewed; the change summary says why it changed or not. `CHANGELOG.md` is not
  edited by hand.

### 7. Shared guideline and skills

- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`, section "Identities": never
  change an ID by hand; `okfreq move` is the only way, on the user's request; preview first, then
  `--yes`, then `okfreq update-coverage` and `okfreq lint`; correct the listed citations. In "Lifecycle
  and approval": a move keeps `approved_by` and `approved_at`. The two installed copies
  (`requirements/guidelines/`, `examples/okfreq-examples/requirements/guidelines/`) are regenerated,
  never edited.
- `skills/okfreq-gardening/SKILL.md`: "Never renumber existing IDs" becomes never by hand, only with
  `okfreq move`. Phase 6b names it for a requirement in the wrong scope, once the user has approved
  the proposed mapping.
- `skills/okfreq/SKILL.md`: guardrail 3, in the same way, with a route to the procedure.
- `skills/okfreq/references/operations.md`: the full procedure, both modes, what is only listed, the
  refusals and the recovery, complete without the documentation site.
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
- Creating, renaming or removing a scope in `config.yml`.
- A forwarding requirement, a redirect in the HTML report, and an undo command.
- Studio's repository and the release.

## Evidence

New tests go in `tests/test_okfreq_move.py`, with their requirement markers, except where a file is
named. "Unchanged" means that every file of the project is compared byte for byte.

- **C1**: `okfreq move ID --scope SCOPE` without `--yes` prints the report of section 3, with its exact
  text for one prepared project, exits 0, and the project is unchanged.
- **C2**: with `--yes`, the old file is gone and the new one is in the folder of the scope. The two
  differ only by `id`, `scope`, the old ID, relative links and the Links section; the UUID, an
  unknown field and a YAML comment are the same.
- **C3**: moving an approved requirement leaves `approved_by`, `approved_at` and the lifecycle as they
  were, and `okfreq validate` accepts it. The log entry names both IDs and says "approval kept".
  Another approved requirement that cites it keeps its approval too.
- **C4**: each relation field has its own case: `derives_from`, `depends_on`, `relates_to`,
  `replaced_by`, `derived_by`, `supersedes`, and `superseded_by` with its path.
- **C5**: in bodies, a plain ID, an ID with `#S2`, an ID in a code block, a relative link and a `/` link to
  the moved file are rewritten. In the moved file, a relative link to a file that did not move still
  reaches it. `SwRS-A-0010` is untouched when `SwRS-A-001` moves, and so is a web address.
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
  of this run. Its place and name are those of the answer to Q2.
- **C10**: `tiers/log.md` keeps its former lines byte for byte and gains the entry, with today's heading
  there already, absent, and with no log file.
- **C11**: an ID in a doc, a script, a docstring, the second place of a marker comment, an authored
  index text and `report_example` is listed with its file and line, and is not changed. An ignored
  file is not listed in a git project; a project without git gives the same list for the same files.
- **C12**: each line of the table of refusals has its own case, with the exact message, exit 1 and an
  unchanged project, with and without `--yes`.
- **C13**: a write that fails at each step in turn (settings, new file, other requirement, source, log,
  mapping file, removal), a failed trace check and a Ctrl-C each leave the project unchanged and say
  so, with no temporary file left.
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
- **C17**: on a disposable copy of this repository at the head under test, moving
  `SwRS-OKFSCHEMA-CORE-010` to `okfreq` passes the trace check. No marker names the old ID in the
  configured folders, and the row of `project-feature-coverage.md` that cites it is listed. The
  repository itself is unchanged.
- **C18**: a search of the shipped guideline, the skills and the files of section 6 finds no text that
  still forbids any renumbering without naming `okfreq move`. The tests of the shipped files
  (`tests/test_public_specs.py`, `tests/test_skill_resources.py`, `tests/test_shipped_files.py`) pass.
- **C19**: the installed skills (`okfreq install-skills`) give both modes, the refusals and the recovery
  without a link to `docs/` or `src/`.
- **C20**: `just refresh-okfreq-examples` and the showcase run, with the outcome `move_requirement`; a
  second run leaves no diff.
- **C21**: the tests of `okfreq new` and `okfreq retire` that exist at the base pass unchanged, since
  allocation, `retired_ids` and the log are now shared code.
- **C22**: `just preflight` is green with the new SwRS linked to its source and its tests, and the diffs
  it generates are reviewed.
- **C23**: Q1 to Q4, once answered, each have a test of their exact result.

## Questions for the Chief of Staff

- **Q1. What does the file of the bulk mode hold?** The answers say "from a file", with IDs numbered as
  `okfreq new` does; `intake/request.md` says "from a mapping file".
  - A (recommended): old ID -> target scope, as in `SwRS-DEMO-CORE-004: export`. okfreq gives the
    numbers, as in the single mode, and writes the old -> new mapping itself.
  - B: the shared mapping format, old ID -> new ID. The user then chooses the numbers, which the
    answers and the shared guideline exclude, unless each one is checked against the numbering.
- **Q2. Where is the mapping file written?** The answers say only that it is written. `bulk-purge`,
  which lands next, writes one too and would do the same.
  - A (recommended): a new file for each run in the bundle, `<bundle>/mappings/move-<date>-<n>.yml`,
    to be committed with the move. `--mapping FILE` chooses another place and refuses an existing
    file.
  - B: `--mapping FILE` is required with `--yes`, with no default place.
- **Q3. The requirement is already in the target scope.** The title of the request says "move or
  renumber".
  - A (recommended): refused when its ID already has the prefix and the token of that scope:
    `ID is already in scope NAME.` When the ID does not (its scope's `id_token` changed, or the
    `scope` field was edited by hand), it gets a new number.
  - B: always accepted; the requirement takes the next number of its own scope.
- **Q4. IDs in free frontmatter text**, such as `description`, `exemption_reason` or a custom field. The
  answers name relation fields and bodies only. This repository has one case, in
  `StRS-OKFSCHEMA-OKFKB-001`.
  - A (recommended): rewritten as in bodies, so that no requirement file cites a retired ID.
    `external_id` and `external_url` are left alone.
  - B: listed with the citations found elsewhere, and corrected by hand.
