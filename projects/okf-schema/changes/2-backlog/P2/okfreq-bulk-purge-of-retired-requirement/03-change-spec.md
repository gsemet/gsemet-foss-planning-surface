# okfreq purge: bulk purge of retired requirements

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later, with `trace-compare` and `move` landed. This
change depends on `trace-compare` and lands after `move`.

Two sibling specifications are used as they are, not defined again:

- "the trace-compare specification": `../okfreq-before-after-trace-check-under-a-/03-change-spec.md`
  (mapping format, comparison);
- "the move specification": `../okfreq-move-move-or-renumber-a-requireme/03-change-spec.md` (preview,
  `--yes`, place of the mapping file, all or nothing).

Their own questions are settled as they recommended, in their `02-answers.md`.

Two points are open, at the end: Q1 (a retired requirement that stays and cites one to delete) and
Q2 (a requirement replaced by several). The places that depend on them say so.

## Goal

A project can delete its retired requirements in one command, all of them or those of one scope,
without losing what matters: their numbers are never reused, and a file says which requirement
replaced each one. The command shows the list first, and refuses when something still cites a file
it would delete.

Today `okfreq retire` accepts drafts only, and the shared guideline forbids deleting by hand, so
retired files stay for good. In the bundle behind the request, 58 % of 1,336 requirement files are
retired. That project used a script of its own; its restructure is done, and nothing here migrates
it.

## Decisions

From `02-answers.md`:

1. **Who (bulk-purge-Q1, user).** Every project, with no setting. The command lists first and deletes
   only with `--yes`. The shared guideline allows this path and no other.
2. **Refusal (bulk-purge-Q1, user).** It refuses when a requirement in force or a marker still cites a
   file to delete.
3. **Targets.** `superseded` and `deprecated` requirements only, all or those of a chosen scope. Never
   `draft` (that is `okfreq retire`), `proposed` or `approved`.
4. **What is not a blocking citation.** Citations between purged requirements do not block. Generated
   fields of requirements in force do not count as citations: they are refreshed.
5. **Record.** IDs go to `retired_ids` before any deletion. `tiers/log.md` gets one entry. The mapping
   old -> final replacement in force is written, with chains followed.
6. **Mapping file.** The one format of `trace-compare`, `move` and `bulk-purge`: JSON or YAML, old ID ->
   new ID; several old IDs may map to one new ID; `null` is a requirement purged with no replacement.
7. **As `move` does.** The mapping goes to `<bundle>/mappings/purge-<date>-<n>.yml`, or to another place
   with `--mapping FILE`. The preview and `--yes` work the same way.

Technical consequences, chosen here:

- The command is `okfreq purge`, after the name of its mapping file.
- One blocking citation refuses the whole run. Nothing is purged in part.
- The deletion uses the all-or-nothing mechanism of `move`, and ends with the check of
  `trace-compare`: a purge must lose no trace evidence.
- "In force" at the end of a chain means neither `superseded` nor `deprecated`, as `_is_live` in
  `core.py` already reads it. A replacement that is still a `draft` is therefore kept in the mapping.
- `purge` itself refreshes `derived_by`, `supersedes` and the Links sections that name a deleted
  requirement, so no broken link is left. Coverage fields and indexes are refreshed by the usual
  commands, as after `move`.

## What changes

### 1. The command

```console
okfreq purge [--scope SCOPE] [--mapping FILE] [--path PATH] [--yes]
```

- The code is a new module, `src/okf_schema/okfreq/purge.py`, that separates building the plan (reads
  only) from applying it. The command in `src/okf_schema/okfreq/cli.py` stays thin.
- What `move` already has is shared, not copied: whole-ID search, marker pattern, list of citations
  elsewhere, place of the mapping file, copy and restore, log entry.
- Without `--scope`, every scope. With it, the requirements whose `scope` field is that scope,
  without regard to case.
- The lifecycle is read from the configured field (`lifecycle_field`). A project's own value, such as
  `archived`, is never purged.
- Exit 0 for a preview, a completed purge and an empty list; 1 for a refusal or a failure.
- Nothing to purge, with or without `--yes`: `No superseded or deprecated requirement to purge.` (with
  `in scope NAME` when one is given). No file is written.
- Files are read once, whatever the number of IDs: the real case is hundreds of IDs in a large
  project.

### 2. What counts as a citation

A requirement cites a file to delete when one of these names it:

- a relation field: `derives_from`, `depends_on`, `relates_to`, `replaced_by`, or `superseded_by` with
  its path;
- any other frontmatter text, such as `description` or a custom field;
- its body, code blocks included: the whole ID, with or without `#S<n>`, or a link to the file.

These do not count:

- the generated `derived_by` and `supersedes`, and the generated Links section;
- `external_id`, `external_url`, and an ID inside a web address, as in `move`;
- `SwRS-A-0010` when `SwRS-A-001` is purged: whole IDs only.

Which requirements are read: those in force, drafts included. For a retired one that stays, see Q1.

A marker cites a file to delete when `move` would rewrite it: any marker line that names the ID, for the
three configured keywords, in the configured source and test folders. That includes a verb the folder
does not count, and a marker on an upper-tier requirement, which `okfreq retire` does not see.

An ID found anywhere else (docs, scripts, comments that are not markers, `report_example`) does not
block. It is listed, as in `move`.

### 3. The final replacement

- `deprecated`: `null`.
- `superseded`: follow `superseded_by` from one requirement to the next until one is in force, through
  requirements that this run purges or not. That one is the new ID.
- A chain that ends on a `deprecated` requirement gives `null`.
- `replaced_by`: see Q2.

The new ID is always a requirement that is in the bundle after the purge.

### 4. What a purge writes

| Where | Change |
|---|---|
| Purged requirements | Files removed. Folders and their `index.md` stay. |
| Requirements that stay | The purged IDs leave `derived_by` and `supersedes`; the Links section is projected again. An emptied list stays `[]`, as `okfreq update-coverage` writes it. Everything else is unchanged, approval included. |
| `config.yml` | The purged IDs are added to `retired_ids`; comments and layout stay. An ID already there is not added twice. |
| `tiers/log.md` | One entry for the run, under today's heading. |
| Mapping file | Old ID -> new ID or `null`, for every purged requirement, in the natural order of the IDs. |

- **Mapping file.** `<n>` is the first free number of the day, from 1. `--mapping FILE` refuses an existing
  file.
- **Log entry**, on one line, with the scope or "all scopes". The path is in code, not a link, because a
  link would leave `tiers/`:

  ```markdown
  - Purged 12 retired requirements (scope core): 10 superseded, 2 deprecated. Their numbers are never reused. Old ID to replacement: `requirements/mappings/purge-2026-12-26-1.yml`.
  ```

### 5. The preview and the result

Without `--yes`, the command writes nothing and prints:

```text
To purge: 3 requirements (2 superseded, 1 deprecated), all scopes
  SwRS-DEMO-CORE-003 (superseded, now SwRS-DEMO-CORE-007): requirements/tiers/swrs/core/SwRS-DEMO-CORE-003.md
  SwRS-DEMO-CORE-004 (superseded, now SwRS-DEMO-CORE-007): requirements/tiers/swrs/core/SwRS-DEMO-CORE-004.md
  SwRS-DEMO-CORE-005 (deprecated, no replacement): requirements/tiers/swrs/core/SwRS-DEMO-CORE-005.md
Requirements whose generated fields change: 2
  requirements/tiers/strs/core/StRS-DEMO-CORE-001.md
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-007.md
Cited elsewhere, not changed: 1
  docs/export.md:12: SwRS-DEMO-CORE-003
Nothing was written. Pass --yes to purge.
```

- A superseded requirement whose chain ends on nothing in force shows
  `(superseded, no replacement in force)`.
- The lists are complete, never cut. When entries of `tiers/log.md` link to a purged file, the line of
  `move` about old links in the log is printed too.
- With `--yes`, the plan is built again from the files. The same report is printed without its last
  line, then:

  ```text
  Purged 3 requirements. Trace check: OK: 41 requirements before, 38 after, 3 mapped; files, marker counts and scenario fragments are the same.
  Mapping: requirements/mappings/purge-2026-12-26-1.yml
  Run okfreq update-coverage and okfreq lint to refresh generated fields and indexes.
  ```

### 6. Refusals

Checked before anything is written, in the preview too. All of them are printed together on standard
error, in place of the report, then exit 1.

| Case | Message |
|---|---|
| Cited by a requirement | `cannot purge OLD (now NEW): cited by ID (derives_from), ID (body, line 42)` |
| Named by markers | `cannot purge OLD (now NEW): markers in src/export.py:12, tests/test_export.py:30` |
| Unknown scope | `unknown scope: NAME; config.yml has: core, export` |
| `superseded` with no usable `superseded_by` | `ID is superseded, but superseded_by names no requirement: correct it first (okfreq validate).` |
| Supersession in a circle | `supersession cycle A -> B -> A: correct it first.` |
| `--mapping` names an existing file | `FILE already exists; choose another name.` |
| A file to change or delete resolves outside the project | `FILE leaves the project; it is not changed.` |

- `(now NEW)` helps to correct the citation; it is `(no replacement)` when there is none.
- The line number is the one in the file, frontmatter included.
- A requirement cited by both a requirement and a marker gives both lines.
- Errors that `okfreq` already gives for a broken bundle are unchanged.

### 7. All or nothing

Section 5 of the move specification applies: plan built first, copies outside the project
(`okfreq-purge-*`), restore on any failure and on Ctrl-C, `Nothing was changed.`, and the list
`Restore PROJECT-FILE from COPY` when a file cannot be put back. What differs:

- `retired_ids` is written first, before any deletion.
- The check calls the comparison of `trace-compare` in memory, with the mapping of this run. Any
  difference is a failure. The command also checks that no purged ID is left in the bundle.
- **Limit, stated in the docs:** a process killed from outside restores nothing. Because an ID already in
  `retired_ids` is accepted, `okfreq purge` can be run again to finish; the second mapping file then
  holds only what was left.

### 8. Documentation

- `docs/source/reference/okfreq-cli.md`: a section "Purge retired requirements" with the command, what
  blocks, the final replacement, the refusals, the failure behaviour and the limits. The paragraph on
  deleting by hand names both `retire` and `purge`.
- **Limits to state.** The text of a purged requirement is then only in version control, so commit
  before purging. The History of the HTML reports no longer shows it. The coverage of the JSON
  report can change, because that report counts retired requirements as targets.
- `docs/source/reference/okfreq-configuration.md`: the row `retired_ids`.
- `docs/source/reference/okfreq-frontmatter.md`: the rows `deprecated` and `superseded` of the lifecycle
  states ("Kept for history").
- `docs/source/explanation/okfreq-choices.md`: the sentence "Only `okfreq retire` deletes".
- `docs/source/how-to/okfreq-build-requirement-base.md`: published requirements are archived or
  superseded, and can then be purged.
- `docs/source/explanation/project-feature-coverage.md`: one row.
- `docs/spec/okf-rec.md`: the two lifecycle rows that say "Kept", section "Replacement" (a superseded
  requirement keeps its file until it is purged), what `purge` must refuse and record, and the table
  "Workflow". `docs/source/specifications/okf-rec.md`: section "Replace a requirement".
- `README.md`: its list of lifecycle commands. `CHANGELOG.md` is not edited by hand.

### 9. Shared guideline and skills

- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`, section "Identities": a retired
  requirement stays until `okfreq purge`, the only way to delete it, on the user's request; preview
  first, correct what blocks, then `--yes`, then `okfreq update-coverage` and `okfreq lint`. "Never
  delete a file without `okfreq retire`" names both commands. The two installed copies
  (`requirements/guidelines/`, `examples/okfreq-examples/requirements/guidelines/`) are regenerated,
  never edited.
- `skills/okfreq-gardening/SKILL.md`: Phase 6 gains the command. In Phase 6b, "Never delete a published
  requirement; supersede or archive it" gains the purge as a later, separate step that the user asks
  for.
- `skills/okfreq/references/operations.md`: a row in the lifecycle table and the full procedure (what
  blocks, refusals, mapping, recovery), complete without the documentation site. Its paragraph
  "Never delete a requirement file by hand" names the command.
- `skills/okfreq/SKILL.md`: a route to that procedure.
- `DEFAULT_CONFIG` and the shipped schemas do not change: there is no setting.

### 10. Requirements, example, tests

- One new SwRS in scope `okfreq`, made with `okfreq new swrs`, `proposed`, derived from
  `StRS-OKFSCHEMA-OKFREQ-001`, related to `SwRS-OKFSCHEMA-OKFREQ-007` and `-011`, with scenarios for the
  preview, the confirmed purge, the refusals and the failure.
- `tests/test_okfreq_purge.py` is added to `test_dirs` of the scope `okfreq` in
  `requirements/config.yml`. Generated fields, indexes and `requirements/tiers/log.md` follow.
- `examples/okfreq-examples/showcase.py` gains one outcome, `purge_retired`: refused while cited, preview,
  purge, mapping read back, number not reused. `tests/test_examples.py` counts the outcomes and
  `examples/okfreq-examples/README.md` lists them. The superseded requirement of the checked-in
  example, `SwRS-CORE-003`, stays: the report example shows it.

## Out of scope

- Purging a draft, a requirement in force, one chosen requirement, or a project's own lifecycle value.
- Correcting the citations that block, or purging the others in spite of them.
- Changing docs, scripts or any file that is only listed.
- `okfreq retire`, `archive` and `supersede`; the mapping format and `trace-compare`; `okfreq move`.
- A project setting, an automatic purge, an undo command, and an archive of the deleted text.
- Purging anything in this repository or in Studio's, and the release.

## Evidence

New tests go in `tests/test_okfreq_purge.py`, with their requirement markers, except where a file is
named. "Unchanged" means that every file of the project is compared byte for byte.

- **C1**: `okfreq purge` without `--yes` prints the report of section 5, with its exact text for one
  prepared project, exits 0, and the project is unchanged.
- **C2**: with `--yes`, in a project that has the five lifecycles, exactly the `superseded` and
  `deprecated` files are gone. The `draft`, `proposed` and `approved` ones are there.
- **C3**: `--scope` purges that scope only, with its name in another case too.
- **C4**: every purged ID is in `retired_ids`, with the comments of `config.yml` kept, and `okfreq new` does
  not give the highest purged number again.
- **C5**: `tiers/log.md` keeps its former lines byte for byte and gains exactly one entry, with the text of
  section 4, whatever the number of purged requirements.
- **C6**: the mapping file is read by the mapping reader of `trace-compare` and holds exactly the purged
  IDs. One case each: a direct replacement, a chain of three, two old IDs with one replacement, a
  chain through a retired requirement of another scope that nothing blocks, a chain that ends on a
  `draft`, one that ends on a `deprecated`, and a `deprecated` requirement (`null`).
- **C7**: its place is `<bundle>/mappings/purge-<date>-1.yml`, then `-2` for a second purge on the same day.
  `--mapping FILE` writes there, in JSON for a `.json` name, and refuses an existing file.
- **C8**: each kind of citation of section 2 blocks in its own case, with the exact message, exit 1 and an
  unchanged project, with and without `--yes`: each relation field a requirement in force can hold, a
  frontmatter text, a plain ID in a body, one with `#S2`, one in a code block, a link to the file.
- **C9**: each marker verb blocks, and so do a verb the folder does not count and a marker on an StRS.
- **C10**: these do not block: a citation between two purged requirements, `derived_by`, `supersedes`,
  the Links section, `external_id`, a web address, a longer ID that starts the same way, and an ID in
  a doc, which is listed with its file and line.
- **C11**: with two blocked requirements and a third that is free, both blocks are printed and the third is
  not deleted.
- **C12**: a requirement in force that replaced a purged one keeps all its bytes but `supersedes`,
  `derived_by` and the Links section. An approved one keeps `approved_by` and `approved_at`.
- **C13**: after a purge, `okfreq update-coverage` and `okfreq lint`, the commands `okfreq validate`,
  `okfreq update-coverage --check` and `okfreq lint --check` exit 0. The only new finding is `W2` for
  links in the log history.
- **C14**: `okfreq trace --json` before and after, compared by the command `okfreq trace-compare` with the
  mapping file the purge wrote, exits 0.
- **C15**: every other line of the table of refusals has its own case, as in C8.
- **C16**: a failure at each step in turn (settings, mapping, requirement, log, deletion), a failed trace
  check and a Ctrl-C each leave the project unchanged and say so, with no temporary file left. When a
  file cannot be put back either, the message names it and its copy.
- **C17**: `retired_ids` is on the disk before the first file is deleted. A project left with purged IDs in
  `retired_ids` and some files still there is finished by a second `okfreq purge --yes`.
- **C18**: nothing to purge gives the exact line, exit 0 and an unchanged project, with and without
  `--yes`. So does `okfreq purge --path requirements` on this repository at the head under test.
- **C19**: default and configured values, one case per line:
  - default lifecycle field and marker keywords: purged, and blocked by a marker;
  - custom `lifecycle.field` and custom keywords: the same results;
  - a custom lifecycle value `archived`: never purged.
- **C20**: host matrix, a file that cannot be deleted:
  - Windows (CI job `cross-platform`): a requirement file held open by another program gives the
    failure of section 7, and the project is unchanged.
  - Linux (CI job `preflight`): the same with a folder that refuses the deletion, or an injected
    failure where the job runs as an administrator.
- **C21**: on a generated bundle of 1,336 requirements, 672 of them retired, the purge succeeds, and each
  project file is opened the same number of times as with one retired requirement.
- **C22**: a search of the shipped guideline, the skills and the files of section 8 finds no text that
  still says a retired requirement can never be deleted. The tests of the shipped files
  (`tests/test_public_specs.py`, `tests/test_skill_resources.py`, `tests/test_shipped_files.py`) pass.
- **C23**: the installed skills (`okfreq install-skills`) give the procedure, the refusals and the recovery
  without a link to `docs/` or `src/`.
- **C24**: `just refresh-okfreq-examples` and the showcase run, with the outcome `purge_retired`; a second
  run leaves no diff.
- **C25**: the tests of `okfreq retire` and `okfreq move` that exist at the base pass unchanged.
- **C26**: `just preflight` is green with the new SwRS linked to its source and its tests, and the diffs it
  generates are reviewed.
- **C27**: Q1 and Q2, once answered, each have a test of their exact result.

## Questions for the Chief of Staff

- **Q1. A retired requirement that stays cites one to delete.** It happens only with `--scope`: for
  example `SwRS-EXPORT-002`, superseded, stays, and its `superseded_by` points to `SwRS-CORE-003`,
  which goes. The answers speak of requirements in force only, but the link would be broken and
  `okfreq validate` would fail.
  - A (recommended): it blocks, like one in force. The message names it; purging every scope, or the
    other scope first, solves it.
  - B: `purge` rewrites its relations to the final replacement. A citation in its text still blocks.
- **Q2. A requirement replaced by several.** The mapping holds one new ID. `superseded_by` is the main
  replacement, `replaced_by` lists the others.
  - A (recommended): follow `superseded_by` only, as `okfreq` does for links. The others are shown in the
    preview (`also replaced by ID`) and in a YAML comment beside the entry, so they are not lost. If
    the main chain ends on nothing in force, the entry is `null`, even when another replacement is in
    force.
  - B: the same, but when the main chain ends on nothing in force, take the first of `replaced_by` whose
    chain does.
