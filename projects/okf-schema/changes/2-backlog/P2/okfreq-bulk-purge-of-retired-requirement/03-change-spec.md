# okfreq purge: bulk purge of retired requirements

Project: okf-schema. Destination: running batch batch-03. The release is out of scope.
Base: `origin/main` at `5bfe42a` (0.21.0) or later, with `trace-compare` and `move` landed. This
change depends on `trace-compare` and lands after `move`.

Two sibling change requests are used as they are, not defined again. They are cited by name and by
section title:

- `trace-compare` (CR-125, "okfreq: before/after trace check under a mapping"): sections "The mapping
  file" and "`okfreq trace-compare`" (the comparison);
- `move` ("okfreq move: move a requirement to another scope"): sections "What a move writes", "The
  preview and the result" and "All or nothing". The `mappings/` folder of the bundle, and its place in
  the documented layouts, come from `move`.

In this text, "retired" means the lifecycle value `superseded` or `deprecated`, and nothing else.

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
8. **A retired requirement that stays** and cites one to delete blocks the purge, like one in force.
9. **Several replacements.** The mapping follows `superseded_by` only. The others, from `replaced_by`,
   are shown in the preview and in a comment of the mapping file.
10. **Second run after a killed one.** It finishes the purge. A replacement already purged ends the chain
    with `null`.
11. **Scope no longer in `config.yml`.** `--scope` can name it when requirements still carry it.
12. **Approved requirements** whose generated fields are refreshed get no special mark, in the preview or
    in the log.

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
- A scope is known when `config.yml` lists it or when at least one requirement, of any lifecycle, carries
  it. `okfreq new` accepts a scope that `config.yml` does not list, and a restructure can remove one
  from the settings while retired files keep it. The output writes the name as `config.yml` does, or
  else as the requirements do.
- The lifecycle is read from the configured field (`lifecycle_field`). A project's own value, such as
  `archived`, is never purged. `okfreq archive` writes `deprecated`, so what it archived can be.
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

Which requirements are read: every one that stays, whatever its lifecycle. That is those in force, drafts
included, those with a project's own value such as `archived`, and, with `--scope`, the retired ones of
the other scopes. For example, `okfreq purge --scope core` is refused while `SwRS-EXPORT-002`,
superseded, has a `superseded_by` that points to `SwRS-CORE-003`: the link would be broken. Purging every
scope, or `export` first, solves it.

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
- A chain that ends on a requirement already purged gives `null`. That is a `superseded_by` whose file is
  gone and whose ID, read from the file name, is in `retired_ids`. A killed run can leave this state
  (section 7).
- `replaced_by` is never followed. Its IDs are shown as the requirement writes them, in the preview and in
  the mapping file. When the main chain gives `null`, the entry stays `null`, even if another
  replacement is in force.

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
  file. The other replacements are a YAML comment beside the entry. JSON has no comments: with a `.json`
  name they are only in the report.

  ```yaml
  SwRS-DEMO-CORE-003: SwRS-DEMO-CORE-007
  SwRS-DEMO-CORE-004: SwRS-DEMO-CORE-007  # also replaced by SwRS-DEMO-CORE-008
  SwRS-DEMO-CORE-005: null
  ```

- **Log entry**, on one line, with the scope or "all scopes". It does not name the approved requirements
  whose generated fields changed. The path is in code, not a link, because a
  link would leave `tiers/`:

  ```markdown
  - Purged 12 retired requirements (scope core): 10 superseded, 2 deprecated. Their numbers are never reused. Old ID to replacement: `requirements/mappings/purge-2026-12-26-1.yml`.
  ```

### 5. The preview and the result

Without `--yes`, the command writes nothing and prints:

```text
To purge: 3 requirements (2 superseded, 1 deprecated), all scopes
  SwRS-DEMO-CORE-003 (superseded, now SwRS-DEMO-CORE-007): requirements/tiers/swrs/core/SwRS-DEMO-CORE-003.md
  SwRS-DEMO-CORE-004 (superseded, now SwRS-DEMO-CORE-007, also replaced by SwRS-DEMO-CORE-008): requirements/tiers/swrs/core/SwRS-DEMO-CORE-004.md
  SwRS-DEMO-CORE-005 (deprecated, no replacement): requirements/tiers/swrs/core/SwRS-DEMO-CORE-005.md
Requirements whose generated fields change: 3
  requirements/tiers/strs/core/StRS-DEMO-CORE-001.md
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-007.md
  requirements/tiers/swrs/core/SwRS-DEMO-CORE-008.md
Cited elsewhere, not changed: 1
  docs/export.md:12: SwRS-DEMO-CORE-003
Nothing was written. Pass --yes to purge.
```

- A superseded requirement whose chain ends on nothing in force shows
  `(superseded, no replacement in force)`, a replacement already purged included. Several other
  replacements are separated by commas, in the order of `replaced_by`.
- An approved requirement whose generated fields change is listed with the others, with no mark of its
  own: its text and its approval do not change.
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
| Scope in neither `config.yml` nor a requirement | `unknown scope: NAME; config.yml has: core, export; requirements also have: legacy` |
| `superseded`, and `superseded_by` is absent or names neither a requirement nor one already purged (section 3) | `ID is superseded, but superseded_by names no requirement: correct it first (okfreq validate).` |
| Supersession in a circle | `supersession cycle A -> B -> A: correct it first.` |
| `--mapping` names an existing file | `FILE already exists; choose another name.` |
| A file to change or delete resolves outside the project | `FILE leaves the project; it is not changed.` |

- `(now NEW)` helps to correct the citation; it is `(no replacement)` when there is none.
- `; requirements also have: ...` is there only when requirements carry a scope that `config.yml` does not
  list.
- The line number is the one in the file, frontmatter included.
- A requirement cited by both a requirement and a marker gives both lines.
- Errors that `okfreq` already gives for a broken bundle are unchanged.

### 7. All or nothing

The section "All or nothing" of the `move` specification applies: plan built first, copies outside the
project (`okfreq-purge-*`), restore on any failure and on Ctrl-C, `Nothing was changed.`, and the list
`Restore PROJECT-FILE from COPY` when a file cannot be put back. What differs:

- The order is `retired_ids`, the mapping file, the requirements that stay, the log, then the deletions.
  Whenever a file is missing, its number is already retired and its replacement already recorded.
- The check calls the comparison of `trace-compare` in memory, with the mapping of this run. Any
  difference is a failure. The command also checks that no purged ID is left in the bundle.
- **Limit, stated in the docs:** a process killed from outside restores nothing. `okfreq purge --yes`, run
  again, finishes: an ID already in `retired_ids` is accepted, and a replacement whose file is already
  deleted ends the chain with `null`. The second run writes its own mapping file and log entry, for
  what was left only. The docs say that the first mapping file holds the full replacements, and to
  keep it.

### 8. Documentation

- **Words.** The HTML reports, `docs/source/reference/okfreq-cli.md` and
  `skills/okfreq/references/operations.md` call `superseded`, `deprecated` and `archived` "retired". The
  docs and the skill procedure therefore say that a purge takes the lifecycle values `superseded` and
  `deprecated` only (`deprecated` is what `okfreq archive` writes), and that a requirement with a
  project's own value `archived` stays.
- `docs/source/reference/okfreq-cli.md`: a section "Purge retired requirements" with the command, what
  blocks and how to solve it, the final replacement, the refusals, the failure behaviour and the
  limits. The paragraph on deleting by hand names every command that deletes a requirement file at the
  base: `retire`, `move` and `purge`.
- Where `move` documents the `mappings/` folder, the text names `purge` too.
- **Limits to state.** The text of a purged requirement is then only in version control, so commit
  before purging. The History of the HTML reports no longer shows it. The coverage of the JSON
  report can change, because that report counts retired requirements as targets.
- `docs/source/reference/okfreq-configuration.md`: the row `retired_ids`.
- `docs/source/reference/okfreq-frontmatter.md`: the rows `deprecated` and `superseded` of the lifecycle
  states ("Kept for history").
- `docs/source/explanation/okfreq-choices.md`: the sentence "Only `okfreq retire` deletes", as `move` left
  it, gains `purge`.
- `docs/source/how-to/okfreq-build-requirement-base.md`: published requirements are set to `deprecated`
  (`okfreq archive`) or `superseded` (`okfreq supersede`), and can then be purged.
- `docs/source/explanation/project-feature-coverage.md`: one row.
- `docs/spec/okf-rec.md`: the two lifecycle rows that say "Kept", section "Replacement" (a superseded
  requirement keeps its file until it is purged), what `purge` must refuse and record, and the table
  "Workflow". `docs/source/specifications/okf-rec.md`: section "Replace a requirement".
- `README.md`: its list of lifecycle commands. `CHANGELOG.md` is not edited by hand.

### 9. Shared guideline and skills

- `src/okf_schema/data/requirements/guidelines/requirements.guidelines.md`, section "Identities": a retired
  requirement stays until `okfreq purge`, the only way to delete it, on the user's request; preview
  first, correct what blocks, then `--yes`, then `okfreq update-coverage` and `okfreq lint`. Two
  sentences that are there today change:
  - "Retire published requirements with `okfreq archive` or `okfreq supersede`, never by deleting the
    file": never by deleting it by hand; `okfreq purge` can delete it afterwards.
  - "Never delete a file without `okfreq retire`": it names every command that deletes a requirement file
    at the base, `retire`, `move` and `purge`.

  The two installed copies (`requirements/guidelines/`,
  `examples/okfreq-examples/requirements/guidelines/`) are regenerated, never edited.
- `skills/okfreq-gardening/SKILL.md`: Phase 6 gains the command. In Phase 6b, "Never delete a published
  requirement; supersede or archive it" gains the purge as a later, separate step that the user asks
  for.
- `skills/okfreq/references/operations.md`: a row in the lifecycle table and the full procedure (which
  lifecycle values, what blocks, refusals, mapping, recovery), complete without the documentation
  site. Its paragraph "Never delete a requirement file by hand" names the three commands.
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
  `derived_by` and the Links section. An approved one keeps `approved_by` and `approved_at`; the preview
  lists it with no mark, and the log entry does not name it.
- **C13**: after a purge, `okfreq update-coverage` and `okfreq lint`, the commands `okfreq validate`,
  `okfreq update-coverage --check` and `okfreq lint --check` exit 0. The only new finding is `W2` for
  links in the log history.
- **C14**: `okfreq trace --json` before and after, compared by the command `okfreq trace-compare` with the
  mapping file the purge wrote, exits 0.
- **C15**: every other line of the table of refusals has its own case, as in C8.
- **C16**: a failure at each step in turn (settings, mapping, requirement, log, deletion), a failed trace
  check and a Ctrl-C each leave the project unchanged and say so, with no temporary file left. When a
  file cannot be put back either, the message names it and its copy.
- **C17**: `retired_ids` and the mapping file are on the disk before the first file is deleted. A project
  left with purged IDs in `retired_ids` and some files still there is finished by a second
  `okfreq purge --yes`. For a cut chain, see C28.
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
  still says a retired requirement can never be deleted, or that names `okfreq retire` as the only
  command that deletes. The guideline, `okfreq-cli.md` and `operations.md` each name `retire`, `move` and
  `purge`; the last two also say that `archived` is not purged. The tests of the shipped files
  (`tests/test_public_specs.py`, `tests/test_skill_resources.py`, `tests/test_shipped_files.py`) pass.
- **C23**: the installed skills (`okfreq install-skills`) give the procedure, the refusals and the recovery
  without a link to `docs/` or `src/`.
- **C24**: `just refresh-okfreq-examples` and the showcase run, with the outcome `purge_retired`; a second
  run leaves no diff.
- **C25**: the tests of `okfreq retire` and `okfreq move` that exist at the base pass unchanged.
- **C26**: `just preflight` is green with the new SwRS linked to its source and its tests, and the diffs it
  generates are reviewed.
- **C27**: two cases, each with its exact result:
  - a requirement that stays cites one to delete: with `--scope core`, a superseded requirement of
    `export` whose `superseded_by` points into `core` blocks with the message of section 6, and the
    project is unchanged; purging `export` first, or every scope, succeeds. Without `--scope`, a
    requirement whose lifecycle is a project's own `archived` blocks in the same way;
  - a requirement with `replaced_by`: the mapping holds the end of the `superseded_by` chain, and the
    others are in the preview and in the YAML comment. When that chain gives `null`, the entry is
    `null` although another replacement is in force. With a `.json` name, the file is valid JSON and the
    others are in the report.
- **C28**: a chain A -> B -> C, with C in force, left as a killed run leaves it: A, B in `retired_ids`, the
  first mapping file written, B's file deleted, A's still there. The preview shows A as
  `(superseded, no replacement in force)`. A second `okfreq purge --yes` exits 0 and deletes A, its
  mapping file holds only `A: null`, and the first mapping file is unchanged. When B's ID is not in
  `retired_ids`, the run is refused with the message of section 6.
- **C29**: `--scope legacy`, a scope that only requirements carry, purges its retired requirements. A scope
  that neither `config.yml` nor a requirement holds is refused, with the two lists in the message, and
  with the first list alone when every requirement has a configured scope.
