# Verify CR-622 (editing, part 3)

Head: 7531b8a5bc0a5aed94c7ed38a0e1096f8c1f94a3

Carried to 7531b8a: the claims below were judged at 7ec5282 and carry to 7531b8a (own diff identical, see verify-2.md). The three fixes of verify-2.md are re-checked: wording script at 7531b8a gives `701 requirements checked, 269 warnings`, editing 0, base 410; the posted body states 410 -> 269, the Known gaps stack line and the Changes wording. VERIFIED at 7531b8a.

All claims judged at 7ec5282 (pushed head, PR 719, draft; `git rev-parse HEAD` and `git ls-remote` agree). Worktree clean. Evidence files are in `verifier/evidence/`; the base is a scratch export of origin/main (06ceb671) under `scratch/verifier-base` (git archive, no worktree).

## 1. Wording check clean in the scope (7ec5282)
- `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`: exit 0, `701 requirements checked, 268 warnings`; lines under `tiers/strs/editing` or `tiers/swrs/editing`: 0 (`wording-head.txt`).
- Same on the base export: `697 requirements checked, 409 warnings`; editing lines 141; other scopes at base vs head: delivery 42/42, embed 36/36, review 123/123, workspace 67/67 (`wording-base.txt`). No other scope grows.
- Per rule base -> head: description-length 145->75 (-70), title-length 128->85 (-43), one-shall 112->92 (-20), implementation-detail 19->11 (-8), title-imperative 5->5. Matches the PR body (70/43/20/8).
- `just requirements-lint`: not re-run by me, a pre-push item; cited from the Driver's note `before first push at 7ec5282: just requirements-lint: pass` and CI `static` pass.

## 2. Rules the script cannot see (7ec5282)
`work/verifier/check-editing.py` (run: `uv run --no-sync --group requirements python -I .../check-editing.py`, ruamel parse of the 156 StRS/SwRS files of the two folders, output `search2.txt`). Results: description subject is "Markdown OKF Studio/the page/the host SHALL" in all 156; no "the Studio/extension/preview SHALL"; no `markdownOkfSchemaStudio.` or `preview[A-Z]` or backtick in title/description; title == `##` heading and description == Normative behavior text in all 156; every scenario heading of a SwRS has a kind and a capitalised title, and the `scenarios:` list equals the headings; no `### Rationale` or `### Use case diagram` in a SwRS; Verification notes present, before Known issues/Related requirements, with no template comment and not empty; StRS section order correct; no first person in any `user_need` or Preserved stakeholder intent.
- Only 2 hits, both false positives of my own regex (`[a-z ]+` rejects "GitHub-style"/"MyST"): StRS-EDIT-018 "A writer of GitHub-style documents needs ...", StRS-EDIT-019 "A writer of Sphinx and MyST documents needs ..."; both start with "A writer ... needs" and hold "so that". Actor tally of the 19 user needs: 17 "A writer", 1 "A reader", 1 "A writer or a reviewer".
- SwRS-EDIT-011 (old BLOCK-047, id-mapping-2026-12.csv): no `### Rationale` section; the owner decision of 2026-10-29 is in `StRS-EDIT-004` (old BLOCK-006) `### Rationale and constraints` (line 87 of the grep, "Owner decision (2026-10-29): ..."); SwRS-011 derives from StRS-EDIT-004, 014, 012.

## 3. No marker lost, by trace (7ec5282 vs base 06ceb671)
- `okfreq trace requirements --json` at head and, from `scratch/verifier-base` (`--project` pointing at the worktree's environment), at base: `trace-head.json`, `trace-base.json`. `warnings` empty on both, `duplicates`/`non_leaf`/`missing_ids` equal, `accepted` and `validation_tests` equal for every id.
- `implemented`/`tested` sets differ for exactly 8 ids: EDIT-005, 031, 045, 105 and the new 134..137. No other requirement of any scope differs (`implemented`, `tested`; `scenario_markers` grouped by marker/id/fragment: 0 differing groups outside the splits).
- Split table (`split-table.txt`), union original+new vs base original, implementing files: 005/134 11 -> 11, 031/135 5 -> 6, 045/136 6 -> 8, 105/137 3 -> 3; tested files: 17 -> 17, 7 -> 10, 7 -> 11, 8 -> 9; files lost from the union: none for any split; added files are the added `@implements_req` lines (editModeStyles.ts for 136, blockEdits.ts second marker for 135) and tests marked for new scenarios. Scenario-fragment line counts 39->36, 15->15, 24->23, 15->15: the 4 missing are dedup by the trace of same file and fragment after the retargeting below (the raw diff keeps every line: `git diff -U0` in src/test is 53 insertions, 51 deletions, all marker lines).
- Retargeted fragments (not a pure id move): EDIT-005#S10 (old scenario "click above the line", moved to 134) was also written on list-item/card tests, now 005#S3/S4/S1; EDIT-045#S3 on `test/page/modules/listItemMove.test.ts` now 045#S4. I read the tests at 4 sites (runtimeContentPatch 1306 "a click on the first item of a list ...", linkEditModeClick, listItemEditOpen 57, editorWidgets 685 "clicking a word opens the editor with the caret at that word"): the new fragment fits. Disclosed in the PR ("Autonomous decisions") and the log entry; I did not read all of them.
- `just check-markers`: pass (`15 companion file(s), 595 in-force SwRS marked, 12 files on the marker baseline`, exit 0); `git diff origin/main...HEAD -- scripts/marker-baseline.json`: empty.
- `okfreq validate requirements --check-links --project-root .`: exit 0, `701 requirements, 0 errors, 34 warnings` (base: 41 warnings; the 7 removed are broken-link warnings under editing; no new one) (`validate-full.txt`, `validate-base.txt`).
- `just requirements-ids-check`: `check-requirement-ids: passed (4 ids added, 72 refs compared)`.

## 4. No behaviour change (7ec5282)
- `git diff --name-only origin/main...HEAD`: 233 files: the editing folders (4 added: SwRS-EDIT-134..137), `requirements/tiers/log.md`, 50 other requirement files, 27 files in `src/` and `test/`. Nothing else (no `scripts/`, `test/build/`, `package.json`).
- Other-scope requirement files: `git diff -U0` limited to lines naming a split id or Links lines whose cited title changed (generated), plus the 4 split-id citations; nothing else.
- `src/`, `test/`: `git diff -U0 origin/main...HEAD -- src test` filtered by `@implements_req|@tests_req|@accepts_req` leaves no line; all 53+/51- lines are marker lines. No test file `test/build/test_check_requirement_wording.py`, no script change.

## 5. Decisions listed (PR as posted: `evidence/pr-body-posted.md`)
- Splits: the four in the body match the files (005/134, 031/135, 045/136, 105/137, each pair `relates_to` both ways in the frontmatter; scenario moves match the log entry: 005 S10,S11 -> 134 S1,S2; 031 S7,S8,S9,S11 -> 135 S1..S4; 045 S3 -> 136 S1; 105 S1..S3 -> 137 S1..S3 (`new-scenarios.txt`)).
- Uncovered scenarios: scenarios added by this CR are only 051 S7 and 052 S5 (`new-scenarios.txt`); both have no fragment marker at head (`uncovered.txt`); the four new SwRS' scenarios all have a marker. Matches the body. The extra "already without marker at base" sublist is partial (the trace shows many more scenarios without a fragment marker at base and head, about 300); I could not reproduce its selection rule: UNVERIFIED as a complete list (the spec asks only for the new ones).
- Meaning corrected: StRS-EDIT-011 "four sets" matches `PALETTE_MODES = ["strict","gfm","myst","full"]` (settingsRegistry.ts:147); StRS-EDIT-002 read-only text present. Known issues sections exist in exactly 004, 018, 022, 032, 056, as the body says. Wrong-scope list and "one behaviour" reasons: not checked requirement by requirement.
- Wording test untouched: `git diff --stat` on `test/build` and `scripts`: empty.
- Spot-check of 10 requirements old vs new against code/tests: SwRS-EDIT-134 (hr CSS `padding: 12px 0; margin: calc(2em - 12px) 0` in contentBlockStyles.ts:509, test previewStyles), SwRS-EDIT-136 (ResizeObserver and window resize in listItemMove.ts:431-434 for the "resized or rendered again" clause), SwRS-EDIT-061 (setting `rawCopy.balanceEdges` in settingsRegistry.ts:246, key now only in Verification notes), SwRS-EDIT-123 (`shortcutFor` handles ctrlKey/metaKey in editActions.ts), StRS-EDIT-011 (four modes), SwRS-EDIT-011 (blur: `relatedTarget` tested in blockSourceEditor.ts:208), SwRS-EDIT-087 and 132 (text read against their cited tests' descriptions only, not run), StRS-EDIT-002 and 056 Known issues (text only). Depth varies: code read for 134, 136, 061, 011 and StRS-011; text only for the rest.

## 6. Approved StRS (7ec5282)
- Four requirements in `req_lifecycle: approved` under editing: StRS-EDIT-003, 006, 009, 015, no other (grep). Each has `approved_by: gaetan@xeberon.net`, `approved_at: '2026-12-16T19:22:24+01:00'`; `okfreq validate` passes.
- Meaning kept (read the diffs): 003 description and user need reworded, the include clause kept; 006 had 2 SHALL, now 1 (`grep -o SHALL` on the description: 1), the dropped clauses ("clicks the insert point", "Start writing button or Enter", "types in a blank-line block") moved to `Rationale and constraints`, nothing deleted; 009 description same words except the subject, title shortened, user need reworded; 015 description shortened, "keyboard or mouse" and "inside the pane" moved to Rationale and constraints. No scenario id or title changed; Main paths of 003 gained only the Option for new SwRS-EDIT-134 (a split citation). The PR's side-by-side matches the files.
- UNVERIFIED: "The owner's review is requested on this pull request": the forge shows no review request on PR 719 (`reviewRequests: []`, draft). Not a diff fault; the request has to be made before the merge.

## PR description (posted)
- Renders: sections, details fold, tables; 3 comments of old/new statements exist (3 parts, ~40 KB each), as the body says.
- Facts checked: counts 141/0, 409/268, per-rule 70/43/20/8; splits; SwRS-011 rationale moved to StRS-EDIT-004; approved list; marker diff "27 files, 53 insertions, 51 deletions" (`git diff --stat`: 27 files, 53+, 51-).
- Review box unchecked and the Driver's log has `r2 inspector approved at 06ceb671`, `committed as 7ec52829`; consistent.
- Not proof here (Driver or CI, cited only): gates `requirements-lint`, `requirements-ids-check`, `test_check_requirement_wording.py: 12 passed` at 7ec5282 (log notes); CI at 7ec5282 `gh pr checks 719`: static, static-windows, security, embed, viewer-graph, visual 1-4, visual-scope, checks, report pass; integration/acceptance/stress/perf skipped by design. `$CHANTIER handoff CR-622`: long gate line unchecked, none named in chantier.yaml (`ship ... off=['no long gate passed at 7ec5282']`): the Driver's decision, not a defect of the diff.
- Wording: Test plan: "- [ ] Local gates at `7ec5282` ..." -> "- [x] Local gates at `7ec5282` ..."
- Wording: Test plan: "- [ ] Review: approved at `7ec5282`" -> "- [x] Review: approved at `7ec5282`" (log: approved at 06ceb671, committed as 7ec52829)
- Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (checks listed above, at 7ec5282)
- Wording: Lists: "already without marker at base: 076 S1, S3, S4, S5; 072 S4, ..." -> "" (partial list, not what the heading says; or say how it was chosen)
- Wording: Autonomous decisions: "A few stale `@tests_req` fragments of the originals (EDIT-005#S10, EDIT-045#S3) ..." -> add the number of retargeted lines (about 12) and the three targets (005#S1, S3, S4; 045#S4)

## Verdict
UNVERIFIED items (none changes the verdict): review request on the forge; completeness of the "already without marker at base" sublist; depth of the spot-check for 087, 132, StRS-002, 056 (text only); wrong-scope and one-behaviour reasons not checked one by one; `just check`/`just preflight` and the wording test not run by me (CI `static` and the Driver's note).

VERIFIED
