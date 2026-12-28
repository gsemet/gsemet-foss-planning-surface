# Verify CR-710: NOT VERIFIED
Head: c85abb2ae1c7961c882ceb3440aeb757b2c739bd

Failed (2), everything else holds:
- "C11": SwRS MYST-003 S2 has no test marker and was not removed; its row is still false.
- "Owner's answer, emphasize-lines": SwRS MYST-002 S2 was to be corrected; unchanged and false.

Both are one requirement row each (the owner answered on 2026-12-27, `02-answers.md`).
UNVERIFIED: none. Not judged here: the pull request description.

## Failed claims

### C11
Judged at c85abb2. `python -I work/scratch/verifier-ci/c11.py .` (every `scenarios:` id of the 30 MyST SwRS against `git grep @tests_req`):
```
SwRS files 30 status {'stable': 30} scenarios 162 without @tests_req 1 ['MYST-003#S2']
base: scenarios 162 without @tests_req 32
```
- The row at head is unchanged: "GIVEN a document with an admonition kind outside the named list, or an admonition name that is not registered ... THEN the panel is titled Admonition".
- It is false: probe case `unregistered-directive` renders the unresolved block with "Directive {notaregisteredadmonition} is not available outside a full build.", no Admonition panel (base and head alike).
- A test exists for the other half ("an admonition directive of no named kind is titled Admonition and keeps its body", `test/core/render/mystScenarios.test.ts`), without marker.
- `02-answers.md` (2026-12-27): "Toujours l'exigence: keep the behaviour and correct the row (MYST-003 S2 first)". Not applied: `git diff 1b846272 HEAD -- .../SwRS-MDOKFSTUDIO-MYST-003.md` adds a `tested_in_files` line and a Method note only.
- `requirements/tiers/log.md` at head still says "To be decided by the owner".

### Owner's answer, emphasize-lines
Judged at c85abb2. `02-answers.md`: "Garder l'actuel ... only SwRS MYST-002 S2 is corrected. No behaviour change."
- The row at head is unchanged: "GIVEN ... `:lineno-start: 10` and `:emphasize-lines: 2` ... THEN lines are numbered from 10 and the second line is emphasized". The diff of that file touches `tested_in_files` and Method notes only.
- It is false: probe case `emphasize-2-start-10` at head gives lines 10, 11, 12, all with background `rgba(0, 0, 0, 0)`: nothing is emphasized.
- The test marked `#S2` (`codeBlockComfort.requirements.test.ts:66`) writes `:emphasize-lines: 11`, not the row's `2`.

## Claims

C1 holds, c85abb2 against base 1b846272. Requirement pages built for both (`okfreq generate-report ... --html-chunks`), then `python -I work/scratch/verifier-ci/c1.py`:
```
base all paths 184 without Tested 137 without Accepted 124   myst 16: tested 3, accepted 1
head all paths 184 without Tested 124 without Accepted 109   myst 16: tested 16, accepted 16
same path set True; lost Tested []; lost Accepted []; changed outside myst []
```
C2 holds, c85abb2. `just requirements-chunks` (exit 0), then `c2.py` over the ten MyST use case pages: 16 path rows, each "Tested by 1: test/walks/myst.test.ts" and "Accepted by 1:" (`myst.acceptance.ts`; MYST-004 S1 `mystDiagnostics.test.ts`; MYST-008 S2 `mystBlocksWindow.ts`). Built locally, not the CI artifact.

C3 holds, c85abb2. After compile and bundle, Windows: `STUDIO_REQUIRE_CHROMIUM=1 fnm exec -- node scripts/node-test.mjs walks out/test/walks/myst.test.js`: exit 0, tests 16, pass 16, fail 0, skipped 0. CI `visual-3`, PR run and heavy run: the 16 walks listed, "tests 46, pass 46, fail 0, skipped 0".

C4 holds, c85abb2 (spot check, sources restored with `git checkout --`, then `git status` clean).
- Broke `tabs.ts`, `warningBanner.ts`, `labelRename.ts`, `confLocator.ts`: 16 tests, 12 pass, 4 fail: conf walk "Timed out ... waiting for the warning to go from the preview and the problems"; banner count text; rename "the field does not open with the name selected"; both tab panels shown.
- Broke `diagnostics.ts` alone (removed `|| sink.has(document.id)`): 15 pass, 1 fail (the conf walk).

C5 holds, c85abb2. `grep -nE "postMessage|Hook|controller|session\.|executeCommand|vscode\.|send\(..." test/walks/myst.test.ts`: no match (exit 1). Same kind of search on `myst.acceptance.ts`: `onDidChangeTextDocument`, `showTextDocument`, `toggleMaximizeEditorGroup`, `isTrusted`; its one test-API call (`getActivePreviewForTests().documentUri`) reads only. `mystDiagnostics` and `scenarioMystBlocks` accepted paths: conf.py written as the writer does, toolbar clicks and keys, state reads.

C6 holds, c85abb2. Read both MYST-003 S1 walks: requests recorded, all local, KaTeX fonts asserted loaded (`KaTeX_Main`, `KaTeX_Math`, `KaTeX_Size2` in the acceptance), recorder proved by a deliberate request to a foreign local server. Ran: walk locally (C3); acceptance in heavy run, "STEP done: myst-003-s1-formulas (1950 ms)".

C7 holds, c85abb2. Both MYST-004 S1 walks write `conf.py` and wait for the warning to leave and return, no command or reopen between. Walk: run locally, then `git status` clean. Acceptance: green in heavy run (`STEP done: myst-diagnostics`). Its clean tree rests on reading, not on a local real-window run: it writes the saved original back in the path and in `finally`, and a node read/write round trip of `mystconf/conf.py` is byte exact (`true 69`).

C8 holds, c85abb2. Walk compares the whole text and `documentChanges() === 1`; acceptance compares the whole text to one replaced label line, counts 1 change, and one `Ctrl/Cmd+Z` gives the original back. Both ran green (C3; "STEP done: myst-005-s2-label-rename").

C9 holds, c85abb2. `gh run view 52189800891 --json headSha,conclusion,attempt`: c85abb2, success, attempt 2 (`stress (2)` passed on rerun). `acceptance (myst)` log: the 14 new steps "STEP done", "ACCEPTANCE passed: myst.acceptance (trusted) in 44 s". `integration (1)`: "STEP done: myst-diagnostics (6219 ms)"; (2), (3) passed. Job 97 s, test step about 55 s, limits 5 and 3 min.

C10 holds, c85abb2. `git diff 1b846272 HEAD` of `mystDiagnostics.test.ts`: every earlier assertion is still there, moved into the marked function, with more added. `mystBlocksWindow.ts`: one marker line (MYST-024 S2 to S1). Heavy visual logs: "passed:" for myst/v20, v21, v25, v26, v37, v38, v39, v40.

C11 FAILS: see above (31 of the 32 are marked; MYST-003 S2 is not).

C12 holds, c85abb2. `work/gates/check-before-push.log`: "check-markers passed", "requirements-lint passed", "check: passed" (the log names no SHA; the driver's event of 2026-12-27T23:42:07Z says c85abb2). `git diff 1b846272 HEAD --stat -- 'scripts/*baseline*' .secrets.baseline`: empty.

C13 holds for CI, c85abb2. `gh pr checks 848`: every job that runs on a PR passes. `visual-3`: 303 s before (main run 52164199037 at 1b846272), 315 s PR run, 295 s heavy run, all under 540 s.

C14 holds as amended by the owner's standing rule (small product fixes with a test). `src/`: 8 files, all product fixes. StRS diff: MYST-001 only (10 added lines). `grep -rn "acceptance_exemption: true" requirements/tiers/strs`: no match. Fix tests copied onto the base source: tests 90, pass 80, fail 10; same three files at head: 90 pass, 0 fail.

C15 holds, c85abb2. `Main paths` of MYST-001 is the text of spec section 7 under `#### Path S1: Read a captioned listing`; the built page shows its three steps. `scripts/check_main_paths.py requirements`: "108 StRS checked, 749 SwRS citations, all valid" (base 745: plus 4).

## Product fixes by the real flow (`verifier/evidence/before-after.md`)
Judged at c85abb2 against 1b846272, walk bench (`probe.js`, `probe2.js`, 14 cases each tree).
- Grid card parts: base title, header, body, footer; head header, title, body, footer.
- Alert between context tags under a heading: base shows "Rules / The last paragraph." only; head shows panel, note, following text and next section.
- csv-table with no header option: `th` per table base [2,2], head [0,2].
- Context tag opening a list item, or after a blank line in one: no panel on base, panel on head. Directly after the item's text: no panel on either (listed gap).
- Included document with `+++` in a container: base drops the panel's text, and with `:::{note}` the render never becomes ready; head renders all of it.

## The look
Six images in `verifier/evidence/` (`grid-card-{base,head}`, `alert-in-context-{base,head}`, `context-tight-in-list-{base,head}`), each opened: no username, no home folder, no path; each shows what `before-after.md` says.

## Note for the description pass
`work/pr-body.md` lacks what C5, C9 and C13 ask the PR to give (the search, the heavy run link and times, `visual-3` before and after), and its "Known gaps" still lists MYST-003 S2 as open.
