# Move the table tints and dark code SwRS to preview; record approvals

## Goal

The `gfm` scope holds only how GitHub Flavored Markdown renders. Two of the SwRS in it describe the
Studio's own look instead: the table tints (`SwRS-MDOKFSTUDIO-GFM-004`) and the setting that puts
code blocks on a Dark+ background (`SwRS-MDOKFSTUDIO-GFM-012`). The owner decided they belong to
`preview` (answer 1). Other `gfm` SwRS also touch the Studio's own look (`SwRS-MDOKFSTUDIO-GFM-001`
typesetting, `SwRS-MDOKFSTUDIO-GFM-008` code block box and font scale); they stay in `gfm` for now,
a later decision (answer 9).

The owner also approved seventeen approved StRS that the rewrite change requests reworded, and their
approval fields must carry that approval:

- `StRS-MDOKFSTUDIO-MDEXT-001` as it reads after PR #715 (answers 2 and 6);
- the eight StRS of CR-622 and CR-630 (answer 3);
- eight StRS reworded in form only by PRs #715 and #717 (answer 7).

The change touches the requirements bundle, the traceability markers, the record of the December
2026 renumbering, one cell of the project guideline and the matching sentence of the requirements
site's scope list only: no product behaviour, no requirement wording and no test logic changes
(answer 5).

## What changes

### 1. The two SwRS move to `preview` under new ids

The project's rule (`requirements/guidelines/project.guidelines.md`, "Identifiers"): "A requirement
that changes scope later gets a new id by `okfreq supersede`, never by a hand rename." The request
asks to follow the project's id rules, so the ids change; a hand rename or `git mv` is not allowed.

For each of the two SwRS, in `requirements/tiers/swrs/`:

1. Create the replacement in `preview` with `okfreq new`, run as the project runs okfreq
   (`uv run --no-sync --group requirements okfreq new swrs ... --path requirements`), with the same
   title and description, `--project markdown-okf-schema-studio`, `--scope preview`,
   `--lifecycle proposed` and the same `--derives-from`:
   - `SwRS-MDOKFSTUDIO-GFM-004` "A table tints its heading, its even rows and the hovered row",
     derives from `StRS-MDOKFSTUDIO-PREVIEW-001`;
   - `SwRS-MDOKFSTUDIO-GFM-012` "A setting puts code blocks on a Dark+ background in any theme",
     derives from `StRS-MDOKFSTUDIO-GFM-001` (a `preview` SwRS that derives from a `gfm` StRS
     already exists: `SwRS-MDOKFSTUDIO-PREVIEW-015`, the line numbers of code blocks).

   `okfreq new` picks the numbers; at today's `main` (`8840e0af`, last `preview` SwRS
   `PREVIEW-075`) they would be `SwRS-MDOKFSTUDIO-PREVIEW-076` and `-077`. Never hand-allocate them.
   Below, `<NEW-004>` and `<NEW-012>` stand for the ids `okfreq new` gives.
2. Copy into the new file, unchanged, the authored content of the old one: the `scenarios:` list
   (same ids S1, S2, ... and titles), `annotation_exemption`, `exemption_reason`, and the whole body
   (heading, Normative behavior, scenarios, Verification notes, Known issues and Related
   requirements if present). Keep the new file's own `id`, `uuid` and `scope`. No word of the text
   changes.
3. Retire the old one with `okfreq supersede SwRS-MDOKFSTUDIO-GFM-004 <NEW-004> --path requirements
   --yes`, and the same for `SwRS-MDOKFSTUDIO-GFM-012` and `<NEW-012>`. The old files stay in
   `requirements/tiers/swrs/gfm/` as `superseded`. Per "Scenarios of a SwRS" of the project
   guideline, a superseded SwRS declares no `scenarios:`: remove that list from the two old files;
   the rest of their content stays unless `just requirements-lint` asks otherwise.

### 2. The markers follow the new ids

Every `@implements_req` and `@tests_req` that names one of the two old ids names the new one, with
the same scenario fragment. No marker stays on a superseded id. At today's `main` (`8840e0af`) they
are:

- `SwRS-MDOKFSTUDIO-GFM-004` to `<NEW-004>`: `src/core/preview/styles/tableStyles.markers.ts`,
  `test/visual/capture_table_row_colours.py`, `test/visual/tableRowColourScenarios.ts`.
- `SwRS-MDOKFSTUDIO-GFM-012` to `<NEW-012>`: `src/core/configuration/settingsRegistry.ts`,
  `src/core/preview/styles/codeBlockStyles.ts`, `src/page/pageSettings.ts`,
  `test/core/preview/codeBlockStyles.test.ts`, `test/core/render/codeBlockComfort.requirements.test.ts`,
  `test/page/pageSettings.test.ts`, `test/security/package-contract.test.ts`,
  `test/visual/codeBlockComfortScenarios.ts`.

Only the comment lines change. Search the repository again at the head the change starts from
(`git grep -n "GFM-004\|GFM-012"`), since a CR merged before may have added a marker.

### 3. The citations in the bundle follow the new ids

The authored text of other requirements that cites an old id cites the new one, same sentence
otherwise: today the "Related requirements" lines and scenario texts of
`SwRS-MDOKFSTUDIO-GFM-001`, `SwRS-MDOKFSTUDIO-GFM-007`, `SwRS-MDOKFSTUDIO-GFM-008`,
`SwRS-MDOKFSTUDIO-MYST-002` and `SwRS-MDOKFSTUDIO-PREVIEW-015`. The generated fields and Links
blocks (`derived_by` of `StRS-MDOKFSTUDIO-GFM-001` and `StRS-MDOKFSTUDIO-PREVIEW-001`, the indexes
of `requirements/tiers/swrs/gfm/` and `requirements/tiers/swrs/preview/`) are not hand-edited:
`just requirements-update` regenerates them.

The tables and "Hand changes" lines of `requirements/id-mapping-2026-12.md` and
`requirements/id-mapping-2026-12.csv` record the renumbering as it was and keep the old ids;
section 5 changes only the "Open points for the owner" of the `.md`. `scripts/requirements_renumber.py`
(the one-time tool that first wrote that file) names the old ids and is not changed.

### 4. The owner's approvals are recorded

Seventeen StRS are `approved` today with `approved_by` the owner's email and `approved_at` the time
each rewording was written, before the owner had read it. The owner's answers give the approval.
Current stamps, read at `main` `8840e0af` (re-read them at the head the change starts from; never
assume them):

| StRS | File under `requirements/tiers/strs/` | Current `approved_at` | Owner's answer | New `approved_at` |
| --- | --- | --- | --- | --- |
| `MDEXT-001` | `markdown-extensions/` | `2026-12-16T11:13:18+01:00` | "ok", answers 2 and 6 | `2026-12-16T17:40:40+01:00` |
| `EDIT-003`, `EDIT-006`, `EDIT-009`, `EDIT-015` | `editing/` | `2026-12-16T19:22:24+01:00` | "Oui, approuvées", answer 3 | 2026-12-17, time of the change |
| `REVIEW-001`, `REVIEW-002`, `REVIEW-004`, `REVIEW-005` | `review/` | `2026-12-16T21:32:58+01:00` | "Oui, approuvées", answer 3 | 2026-12-17, time of the change |
| `GFM-003` | `gfm/` | `2026-12-16T11:13:18+01:00` | owner approval, answer 7 | 2026-12-17, time of the change |
| `DIAG-001`, `DIAG-002` | `diagrams/` | `2026-12-16T11:16:00+01:00` | owner approval, answer 7 | 2026-12-17, time of the change |
| `PREVIEW-001`, `PREVIEW-004`, `PREVIEW-005` | `preview/` | `2026-12-16T15:07:40+01:00` | owner approval, answer 7 | 2026-12-17, time of the change |
| `TABLE-001` | `tables/` | `2026-12-16T15:07:40+01:00` | owner approval, answer 7 | 2026-12-17, time of the change |
| `TRUST-007` | `trust/` | `2026-12-16T15:07:40+01:00` | owner approval, answer 7 | 2026-12-17, time of the change |

(All ids are `StRS-MDOKFSTUDIO-<token>`.)

For each of the seventeen (answers 4, 6, 7 and the CoS answers 1 and 2):

- `approved_by` stays the owner's email already in the file (it is the owner's in all seventeen
  today);
- `approved_at` is an ISO 8601 datetime with the local UTC offset, the format `okfreq validate`
  requires:
  - `StRS-MDOKFSTUDIO-MDEXT-001`: `2026-12-16T17:40:40+01:00`. The time of the owner's "ok" of
    2026-12-16 was not recorded, so the time the request was first committed to the planning
    surface stands for it (answer 6); the log entry says so. The date is 2026-12-16, not 2026-12-17
    (CoS answer 2). The approval covers MDEXT-001 as it reads after PR #715: legacy bold alert
    markers and coloured spans, no checkboxes (answer 6);
  - the sixteen others: the date 2026-12-17 and the time of day at which the change is made, one
    value for all sixteen (for example `2026-12-17T14:05:00+01:00`), CoS answer 1 and answer 7;
- `verified` is never hand-edited: `just requirements-update` regenerates it as
  `{by: human:<approved_by>, at: <approved_at>}`, which gives it the owner's identity and date;
- `req_lifecycle` stays `approved`; no other field and no word of the body changes.

### 5. The open points of the renumbering are closed

In `requirements/id-mapping-2026-12.md`, section "Open points for the owner" (CoS answer 3):

- the first point (SwRS-GFM-004 and SwRS-GFM-012 in `gfm`) is marked resolved: the owner decided on
  2026-12-16 that they move to `preview`, done as `<NEW-004>` and `<NEW-012>` (named by their
  ids), see `requirements/tiers/log.md`;
- the second point (StRS-MDEXT-001 needs the owner's re-approval) is marked resolved: re-approved
  by the owner on 2026-12-16, see `requirements/tiers/log.md`;
- the third point (SwRS-CORE-090 moved to `delivery`) stays as it is.

The original sentence of each resolved point stays; the resolution is added to it (for example a
trailing "Resolved on <date>: ..."). Nothing else in the file changes.

### 6. The `preview` scope names the Studio's own styling

Two texts say what the `preview` scope holds; both name the Studio's own styling of the content,
with the table tints as the example (CoS answer 4, answer 8):

- `requirements/guidelines/project.guidelines.md`, table of section "Scopes", the "Holds" cell of
  the `preview` row. For example: "The preview around the content: layout and width, theme and
  zoom, toolbar, outline, navigation, find, links, export, the Studio's own styling of the content
  (for example the tints of a table) and the display settings of the content (for example the line
  numbers of code blocks by the Studio's setting)". The `gfm` row and the other rows do not change.
- `test/site/requirementsViewer/scopes.ts`, the `holds` field of the `preview` entry of `SCOPES`
  (the sentence the requirements site shows on the Preview area). For example: "How the page shows
  any content: layout, width, theme, zoom, toolbar, navigation, the Studio's own styling of the
  content (for example the tints of a table) and display settings." It still ends with a full stop
  (`scopes.test.ts` checks it). No other entry changes.

Then run the unit tests of `test/site/requirementsViewer/` (`scopes.test.ts`, `cards.test.ts`,
`home.test.ts` and the others, part of `npm run test:unit` and of `just check`).

### 7. Regeneration and log

- `just requirements-update`, then `just requirements-lint` clean.
- A dated entry in `requirements/tiers/log.md`, under the `## YYYY-MM-DD` heading of the day of the
  change (newest first, one heading per date) with its own `### ` topic, in the form of the existing
  entries:
  - the reason: the `gfm` scope holds no Studio style or display setting, owner decision of
    2026-12-16;
  - the two supersessions, old id to new id; the markers moved; the citations updated;
  - the remaining `gfm` candidates left in place for a later decision: `SwRS-MDOKFSTUDIO-GFM-001`
    and `SwRS-MDOKFSTUDIO-GFM-008` (answer 9);
  - the seventeen approvals recorded, naming the owner's agreement and its date for each group; for
    MDEXT-001, that the time `17:40:40+01:00` is the time the request was committed to the planning
    surface, the owner's "ok" having no recorded time;
  - the two open points of `id-mapping-2026-12.md` closed;
  - the `preview` row of the guideline's scope table and the matching sentence of the site's scope
    list;
  - "Known issues: none added, none removed"; "Tests: none added; markers moved (comment lines
    only)".

### 8. Pull request

- Commit type and scope: `docs: ...` (for example `docs: move the table tints and dark code SwRS
  to preview`). `requirements` is not an allowed scope in
  `.agents/guidelines/git-commit-allowed-scopes.md`; the earlier `docs(requirements): ...` commits
  are not a precedent to follow (answer 10).
- The PR body lists the seventeen StRS under "Approved requirements changed" and the owner's review
  is requested on the PR, as `requirements/guidelines/project.guidelines.md` ("Approved
  requirements") asks.
- The PR changes comment lines in `test/visual/`, so the visual jobs run; nothing they capture
  changes.

## Decisions (from `02-answers.md`)

1. GFM-004 and GFM-012 move to `preview` (owner "ok", 2026-12-16). Done by `okfreq new` and
   `okfreq supersede`, the project's id rule for a scope change.
2. StRS-MDEXT-001 reworded is approved (owner "ok", 2026-12-16).
3. StRS EDIT-003, 006, 009, 015 and REVIEW-001, 002, 004, 005 are approved (owner "Oui,
   approuvées", 2026-12-17).
4. `approved_by` and `verified` carry the owner identity already in each file (`verified` through
   regeneration); `approved_at` is the date of the owner's answer.
5. No perf campaign, no code change, no wording change.
6. CoS 1: the time of day of `approved_at` is the time the change is made, on the date of the
   owner's answer, with the local UTC offset.
7. CoS 2: the MDEXT-001 approval date is 2026-12-16; the eight EDIT and REVIEW StRS are 2026-12-17.
8. CoS 3: `requirements/id-mapping-2026-12.md` marks the two SwRS and the MDEXT-001 re-approval as
   resolved.
9. CoS 4: the `preview` row of the guideline's "Scopes" table also names the Studio's own styling
   of the content, the table tints as an example.
10. Answer 6: the approval covers MDEXT-001 as it reads after PR #715 (legacy bold alert markers and
    coloured spans, no checkboxes), recorded `2026-12-16T17:40:40+01:00` (time of the request's
    first commit, the "ok" having no recorded time), said in the log. The "checkboxes outside list
    items" wording was removed from `01-intent.md` and `intake/request.md`; neither carries it now.
11. Answer 7: GFM-003, DIAG-001, DIAG-002, PREVIEW-001, PREVIEW-004, PREVIEW-005, TABLE-001 and
    TRUST-007 are approved, `approved_at` 2026-12-17; seventeen StRS in all; each file's current
    stamp is read, not assumed.
12. Answer 8: the `preview` `holds` sentence of `test/site/requirementsViewer/scopes.ts` also names
    the Studio's own styling; its tests run.
13. Answer 9: the goal says "two of the SwRS"; GFM-001 and GFM-008 stay in `gfm`, named in "Out of
    scope" and in the log entry.
14. Answer 10: commits are `docs: ...`, no `requirements` scope.

## Out of scope

- Any change to a requirement's title, statement, user need, scenario or verification text.
- Any product code or test behaviour change; any new test. The only non-comment code change is the
  `preview` `holds` sentence of `test/site/requirementsViewer/scopes.ts`.
- Moving other requirements between scopes: `SwRS-MDOKFSTUDIO-GFM-001` and
  `SwRS-MDOKFSTUDIO-GFM-008`, which also describe the Studio's own look, stay in `gfm` (a later
  decision); likewise the `editing` requirements CR-622 noted as candidates for `preview`,
  `workspace` or `trust`.
- Approving or re-approving any requirement other than the seventeen listed.
- The SwRS-CORE-090 open point of `id-mapping-2026-12.md`, the mapping tables and CSV, and
  `scripts/requirements_renumber.py`.
- Any guideline text other than the `preview` row's "Holds" cell (the `markdown-extensions` row
  included), and any `SCOPES` entry other than `preview`.
- A performance campaign.

## Order

Queued after CR-624 (workspace, embed, delivery, checks), CR-623 (GFM spec examples as evidence for
the `gfm` requirements) and CR-625 (home page), which touch the same bundle, `tiers/log.md` and the
requirements site (`01-intent.md`). It starts from the `main` that contains them, and re-runs the
searches of sections 2 and 3 and the stamp reading of section 4 there.

## Evidence

At the pushed head:

1. `git grep -n "SwRS-MDOKFSTUDIO-GFM-004\|SwRS-MDOKFSTUDIO-GFM-012"` lists no `@implements_req` or
   `@tests_req` marker, and no authored citation in `requirements/tiers/` other than the two
   superseded files themselves, the generated `supersedes` and Links of the new ones, and
   `tiers/log.md` (plus the untouched `id-mapping-2026-12.*` tables and
   `scripts/requirements_renumber.py`).
2. The two old files have `req_lifecycle: superseded`, `superseded_by` naming the new id, and no
   `scenarios:`; the two new files are in `requirements/tiers/swrs/preview/`, `scope: preview`,
   `req_lifecycle: proposed`, the same `derives_from`, scenarios and body as the old ones at the
   base. Shown by a diff of each new file against its old file at the base, where only the
   generated and identity fields differ (`id`, `uuid`, `scope`, `status`, `supersedes`,
   `implemented_in_files`, `tested_in_files`, Links).
3. The `implemented_in_files` and `tested_in_files` of each new SwRS list the same files as the old
   one at the base.
4. The seventeen StRS of section 4 have `approved_at` as the table says (MDEXT-001
   `2026-12-16T17:40:40+01:00`, the sixteen others one 2026-12-17 value with a UTC offset), and a
   `verified` event equal to `approved_by` and `approved_at`; `git diff` of each shows only those
   two fields. A list of the seventeen ids with old and new `approved_at` is in the hand-back.
5. `git diff` of `requirements/id-mapping-2026-12.md` shows only the first two lines of "Open
   points for the owner" changed, each still carrying its original sentence and now marked
   resolved; `git diff` of `requirements/guidelines/project.guidelines.md` shows only the `preview`
   row of the "Scopes" table changed; `git diff` of `test/site/requirementsViewer/scopes.ts` shows
   only the `holds` of the `preview` entry changed, and both name the Studio's own styling with the
   table tints as example.
6. The unit tests of `test/site/requirementsViewer/` pass (`scopes.test.ts` among them).
7. `just requirements-lint` passes, and `just requirements-ids-check` passes against `origin/main`.
8. The `tiers/log.md` entry is there, under a heading that `scripts/requirements_log.py --check`
   accepts, and names GFM-001 and GFM-008 as left in place and the source of the MDEXT-001 time.
9. Every commit of the branch is `docs: ...`.
10. `just check` passes locally; the CI of the PR is green (the visual jobs included, as the PR
    changes `test/visual/` comments); the PR body lists the seventeen approved StRS.

## Questions for the Chief of Staff

None. The answers 6 to 10 of `02-answers.md` are applied above.
