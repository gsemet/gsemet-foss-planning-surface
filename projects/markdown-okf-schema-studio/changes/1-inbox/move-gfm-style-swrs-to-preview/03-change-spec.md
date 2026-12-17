# Move the table tints and dark code SwRS to preview; record approvals

## Goal

The `gfm` scope holds only how GitHub Flavored Markdown renders. Two SwRS in it describe the
Studio's own look instead: the table tints (`SwRS-MDOKFSTUDIO-GFM-004`) and the setting that puts
code blocks on a Dark+ background (`SwRS-MDOKFSTUDIO-GFM-012`). The owner decided they belong to
`preview` (answer 1). The owner also approved ten approved StRS that the rewrite change requests
reworded (answers 2 and 3); their approval fields must carry that approval.

The change touches the requirements bundle and the traceability markers only: no behaviour, no
requirement wording and no test logic changes (answer 5).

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

   `okfreq new` picks the numbers; at today's `main` they would be `SwRS-MDOKFSTUDIO-PREVIEW-076`
   and `-077`. Never hand-allocate them. Below, `<NEW-004>` and `<NEW-012>` stand for the ids
   `okfreq new` gives.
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
the same scenario fragment. No marker stays on a superseded id. At today's `main` they are:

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

Not changed: `requirements/id-mapping-2026-12.md` and `scripts/requirements_renumber.py`, which
record the December 2026 renumbering as it was (see the questions).

### 4. The owner's approvals are recorded

Ten StRS are `approved` today with `approved_by` the owner's email and `approved_at` the time each
rewording was written, before the owner had read it. The owner's answers give the approval:

| StRS | Owner's answer | `approved_at` date |
| --- | --- | --- |
| `StRS-MDOKFSTUDIO-MDEXT-001` (`strs/markdown-extensions/`) | "ok", answer 2 | 2026-12-16 |
| `StRS-MDOKFSTUDIO-EDIT-003`, `-006`, `-009`, `-015` (`strs/editing/`) | "Oui, approuvées", answer 3 | 2026-12-17 |
| `StRS-MDOKFSTUDIO-REVIEW-001`, `-002`, `-004`, `-005` (`strs/review/`) | "Oui, approuvées", answer 3 | 2026-12-17 |

For each (answer 4):

- `approved_by` stays the owner's email already in the file (it is the owner's in all ten today);
- `approved_at` is the date of the owner's answer, as an ISO 8601 datetime with its UTC offset, the
  format `okfreq validate` requires (time of day: see the questions);
- `verified` is never hand-edited: `just requirements-update` regenerates it as
  `{by: human:<approved_by>, at: <approved_at>}`, which gives it the owner's identity and date;
- `req_lifecycle` stays `approved`; no other field and no word of the body changes.

### 5. Regeneration and log

- `just requirements-update`, then `just requirements-lint` clean.
- A dated entry in `requirements/tiers/log.md`, under the `## YYYY-MM-DD` heading of the day of the
  change (newest first, one heading per date) with its own `### ` topic, in the form of the existing
  entries: the reason (the `gfm` scope holds no Studio display style or setting, owner decision of
  2026-12-16); the two supersessions, old id to new id; the markers moved; the citations updated;
  the ten approvals recorded, naming the owner's agreement and its date for each; "Known issues:
  none added, none removed"; "Tests: none added; markers moved (comment lines only)".

### 6. Pull request

- Commit scope from `.agents/guidelines/git-commit-allowed-scopes.md` (the earlier requirement
  changes used `docs(requirements): ...`).
- The PR body lists the ten StRS under "Approved requirements changed" and the owner's review is
  requested on the PR, as `requirements/guidelines/project.guidelines.md` ("Approved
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

## Out of scope

- Any change to a requirement's title, statement, user need, scenario or verification text.
- Any code or test behaviour change; any new test.
- Moving other requirements between scopes (for example the `editing` requirements CR-622 noted as
  candidates for `preview`, `workspace` or `trust`).
- Approving or re-approving any requirement other than the ten listed.
- A performance campaign.

## Order

Queued after CR-624 (workspace, embed, delivery, checks), CR-623 (GFM spec examples as evidence for
the `gfm` requirements) and CR-625 (home page), which touch the same bundle and `tiers/log.md`
(`01-intent.md`). It starts from the `main` that contains them, and re-runs the searches of
sections 2 and 3 there.

## Evidence

At the pushed head:

1. `git grep -n "SwRS-MDOKFSTUDIO-GFM-004\|SwRS-MDOKFSTUDIO-GFM-012"` lists no `@implements_req` or
   `@tests_req` marker, and no authored citation in `requirements/tiers/` other than the two
   superseded files themselves, the generated `supersedes` and Links of the new ones, and
   `tiers/log.md`.
2. The two old files have `req_lifecycle: superseded`, `superseded_by` naming the new id, and no
   `scenarios:`; the two new files are in `requirements/tiers/swrs/preview/`, `scope: preview`,
   `req_lifecycle: proposed`, the same `derives_from`, scenarios and body as the old ones at the
   base. Shown by a diff of each new file against its old file at the base, where only the
   generated and identity fields differ (`id`, `uuid`, `scope`, `status`, `supersedes`,
   `implemented_in_files`, `tested_in_files`, Links).
3. The `implemented_in_files` and `tested_in_files` of each new SwRS list the same files as the old
   one at the base.
4. The ten StRS have `approved_at` on the date of the table of section 4 and a `verified` event
   equal to `approved_by` and `approved_at`; `git diff` of each shows only those two fields.
5. `just requirements-lint` passes, and `just requirements-ids-check` passes against `origin/main`.
6. The `tiers/log.md` entry is there, under a heading that `scripts/requirements_log.py --check`
   accepts.
7. `just check` passes locally; the CI of the PR is green (the visual jobs included, as the PR
   changes `test/visual/` comments); the PR body lists the ten approved StRS.

## Questions for the Chief of Staff

1. Time of day of `approved_at`. Answer 4 gives the date of the owner's answer, but the field is a
   datetime with its UTC offset. Which time goes in each: the time of the owner's message, if the
   CoS has it (one for 2026-12-16, one for 2026-12-17)? Or the time the change is made, on the
   answer's date?
2. Date of the MDEXT-001 approval. `02-answers.md` (answer 2) and the request say the owner said
   "ok" on 2026-12-16, but `01-intent.md` says "approved 2026-12-17". Following answer 4, this
   specification uses 2026-12-16; please confirm.
3. Section "Open points for the owner" of `requirements/id-mapping-2026-12.md` still lists the two
   SwRS and the MDEXT-001 re-approval as open. This specification leaves the mapping file as it is
   (a record of the renumbering) and lets the log entry close them. Should the change also mark
   those two points as resolved in the mapping file?
4. The "Holds" column of `preview` in the project guideline ("Scopes") names the display settings
   of the content; the table tints are the Studio's own style, not a setting. Should the change add
   "the Studio's own styling of content (for example the table tints)" to that cell, or does no
   guideline text change?
