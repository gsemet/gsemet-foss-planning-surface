## Summary

The requirements of four syntax scopes (GitHub Flavored Markdown, Markdown extensions, MyST, diagrams) are rewritten under the new requirement guidelines: one short third-person title, one EARS sentence with one SHALL whose subject is "Markdown OKF Studio", user needs in the third person, refusals, boundaries and failures written as scenarios with their kind, and implementation details moved into the verification notes. A requirement that carried two behaviours is split into two. Nothing the extension does changes: only requirement texts, the markers that follow a split, and the timeout of the four visual CI jobs.

This is part 1 of 4; the other scopes follow in later pull requests.

## Deliverables

The four scopes (23 StRS and 93 SwRS read; 104 SwRS after the splits) now give **0** wording warnings, against 85 at the base. The other scopes' warnings are unchanged (598 lines at the head, identical outside these scopes).

| Scope | StRS | SwRS before | Splits | New SwRS |
| --- | --- | --- | --- | --- |
| gfm | 3 | 17 | GFM-011, GFM-014 | GFM-018, 019, 020 |
| markdown-extensions | 2 | 6 | none | none |
| myst | 10 | 26 | MYST-004, 018, 020 | MYST-027, 028, 029, 030 |
| diagrams | 8 | 44 | DIAG-001, 003, 016 | DIAG-045, 046, 047, 048 |

Every SwRS read, with its decision:

- **Split (two behaviours):** GFM-011 (copy in the page / host refusal of invalid requests), GFM-014 (strikethrough / footnotes / pipe-table alignment), MYST-004 (nested admonitions / dropdowns), MYST-018 (Problems view / re-render on `conf.py` change), MYST-020 (source of an unbuildable construct / unclosed fence / `+++` in a container), DIAG-001 (picture / compact size / hidden while edited), DIAG-003 (render reuse / JAR reuse), DIAG-016 (PlantUML includes / include refusals before any process).
- **One behaviour, clauses made scenarios:** every other SwRS of the four scopes (refusals, boundaries and details became scenarios or verification notes).

Each split original keeps its id, its main behaviour and the ids of the scenarios it keeps; each new part is `proposed`, numbered from `S1`, and the two parts reference each other. Markers followed the scenarios (see Changes).

## Changes

- Requirement files of the four scopes: title, description and statement, body order, scenario kinds, verification notes. Generated fields and Links blocks refreshed by `just requirements-update`.
- 11 new SwRS (the table above), created with `okfreq new`.
- Markers: `@implements_req` added at the code of each new part; `@tests_req` lines moved to the new id and fragment (comment lines only in `src/` and `test/`). `scripts/marker-baseline.json` is unchanged.
- Citations that follow a moved behaviour: SwRS-EDIT-008 (DIAG-001 to DIAG-046), SwRS-WORK-011 (MYST-018 to MYST-028), `docs/security-evidence.md` (DIAG-016 to DIAG-048), the Main paths of the StRS of the four scopes; the generated parent titles of SwRS-PREVIEW-007 and PREVIEW-012 and the generated SwRS list of StRS-PREVIEW-001.
- A dated entry in `requirements/tiers/log.md`.
- CI: the `timeout-minutes` of the four `visual` jobs goes from 15 to 20 (workflow, its test `test_workflows.py` and rule 11 of `ci.guidelines.md`). `visual-4` was cancelled at 15 min in two attempts with no failing test, while a healthy run takes 12 to 13.5 min.

### Approved requirements changed (the owner's review is requested before the merge)

Form only, same meaning; `approved_by` and `approved_at` are set on each.

| StRS | Old title | New title |
| --- | --- | --- |
| GFM-003 | GitHub Flavored Markdown renders as on GitHub, safely | A reader reads GitHub Flavored Markdown as on GitHub, safely |
| MDEXT-001 | The Studio's own Markdown additions render safely | A reader reads the Studio's own Markdown additions safely |
| DIAG-001 | A writer reads and inserts Mermaid diagrams that follow the theme | unchanged |
| DIAG-002 | A writer reads PlantUML diagrams without any setup | unchanged |

- GFM-003: description "the Studio SHALL show them" becomes "Markdown OKF Studio SHALL show them"; user need unchanged. In its Main path S2, step 1 "A block quote starts with [!NOTE], [!TIP], [!IMPORTANT], [!WARNING] or [!CAUTION]" now reads "A block quote starts with an alert marker such as [!NOTE]", so that the label fits the requirements map; the five markers are still listed in SwRS-GFM-015, which that path cites. Its path S1 keeps its three states and now cites the split parts GFM-019 (footnote) and GFM-020 (pipe table) next to GFM-014 under state 2. Its scenario S2 title "Unsafe content never renders" becomes "Alerts and raw HTML tables", to match what its path shows. No state is added or removed. (The user need names "A writer" while the title names the reader, as before.)
- MDEXT-001: description subject "the Studio" becomes "Markdown OKF Studio"; user need "A writer who marks a note with a bold word in a block quote, or colours a word, needs the preview to show an admonition and the colour, and never an unsafe colour." becomes "A writer needs a bold word in a block quote to show as an admonition and a coloured word to show its colour, so that no unsafe colour ever reaches the preview."
- DIAG-001: description "the Studio SHALL draw the diagram as a picture sized to the content width in the colours of the preview theme, keep its source available when the diagram fails to render, show a message with the parser reason on demand when the syntax is invalid, and insert a starter flowchart fence that renders at once" becomes "Markdown OKF Studio SHALL draw the diagram in the preview theme colours at the content width, keep its source if it fails, show the parser reason on demand, and insert a starter flowchart"; user need "As a writer, I put a Mermaid diagram in my document, or insert one in a single step, and see the drawn diagram in the preview in the colours of my theme." becomes "A writer needs to put a Mermaid diagram in a document, or insert one in a single step, so that the drawn diagram shows in the preview in the colours of the theme."
- DIAG-002: description subject "the Studio" becomes "Markdown OKF Studio", the sentence is tightened; user need "As a writer, I get PlantUML pictures right after installing the extension, also in Restricted Mode, and learn why a diagram has no picture and what to change instead of seeing a blank block." becomes "A writer needs PlantUML pictures right after installing the extension, also in Restricted Mode, and a cause and a way forward when a diagram has no picture, so that no block stays blank without a reason."

## Impacts

No behaviour change and no visual change. A reader of the requirements finds shorter titles and statements, and each behaviour in one place; code and tests are untouched apart from marker and comment lines and the timeout assertion of the visual jobs in `test/build/test_workflows.py`.

## Blast radius

Grade: **1**. Requirement texts and traceability markers, plus the timeout of the four visual CI jobs (15 to 20 min); no runtime code or UI changes. A plain `git revert` restores the previous texts and markers.

## Autonomous decisions

- Splits follow the rule that two observable behaviours make two SwRS and the cases of one behaviour stay scenarios; each decision is listed above.
- Where a marker pointed at a scenario the test does not check, it was moved to the scenario the test does check, or removed, never guessed: `mystFeatures.test.ts` (MYST-004 S4 to S2), `test/visual/scenarioDefinitions1.ts` (MYST-004 S4 removed: its fixture has no dropdown), and stale MYST-020 S5 lines in `renderReq.syntaxErrors.requirements.test.ts`.
- Meaning corrected, against the code: StRS-GFM-003 scenario S2 title aligned to its path; StRS-MDEXT-002 no longer claims a refusal in its sentence (the refusal stays in SwRS-MDEXT-006); the Rationale of StRS-MYST-007 to 010 no longer cites MYST-007 as a retired source; the Rationale of StRS-DIAG-008 cited a range "033 to 137" and now reads "033 to 036"; the `project` field of SwRS-GFM-004 was set to the project name.

## Known gaps

- **Uncovered scenarios:** no test checks these scenarios, and no test is added since the behaviour does not change: GFM-014 S2, GFM-018 S5 and S6, GFM-020 S1 and S2, DIAG-047 S1, and, in myst, MYST-001 S2, S4; 002 S3; 003 S2, S7; 004 S1; 005 S5, S7; 006 S4; 009 S2, S4, S5, S6; 010 S3, S4; 011 S4, S9, S10; 012 S5, S6; 015 S1, S6, S7; 016 S6; 017 S2, S4; 018 S1, S2, S4; 019 S3, S5; 024 S4. None of these scenarios is new; they had no test marker before the rewrite.
- **Requirements in the wrong scope** (left in place): GFM-001 to 004, 006, 008, 010, 011, 012, 018 look like `preview`; MYST-021 `gfm` or `preview`; MYST-026 `embed`; MYST-018, 019, 028 `workspace` or `preview`; MYST-011, 012 `editing`; DIAG-027 `preview`; DIAG-026, 036 `editing`.
- **Defects left as they are:** StRS-MDEXT-001 and StRS-MYST-001 have an empty "Main paths" section although they declare a scenario; `project: MDOKFSTUDIO` remains on SwRS-MYST-022 and 023.
- The title of StRS-MYST-002 ("A writer sees constructs a build resolves as labelled placeholders") reads awkwardly.
- The wording checks stay advisory warnings in this change.

<details>
<summary>Details</summary>

## Human decisions

- The owner agreed that the rewrite may reword approved StRS, form only, same meaning, with each one listed here for review before the merge.
- The wording checks stay warnings until the last part.

## Test plan

- [x] New or changed tests: No behaviour change; marker and comment lines only, and the visual jobs' timeout assertion (15 to 20) in `test_workflows.py`, run: pass
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at `59ecfe6`, carried to `96448e3` (after it only the CI timeout files changed): `just check` pass at `0428c49` (before two one-step changes of one requirement); at `59ecfe6`: wording script 0 lines in the four scopes, `just requirements-lint`, `just check-markers`, `okfreq validate --check-links` 0 errors, `just requirements-ids-check`
- [x] Evidence: `okfreq trace` before and after at `0428c49` (carried to `96448e3`: after it only the requirement GFM-003 and the CI timeout files changed, no marker): 0 differences for the requirements not split
- [x] Review: approved at `96448e3`
- [x] Verified at `96448e3`
- [x] CI green at `96448e3`

</details>

## Internal references

Part 1 of the requirement-text rewrite (CR-621), stacked on the restructure of the requirements (CR-620), batch-15.
