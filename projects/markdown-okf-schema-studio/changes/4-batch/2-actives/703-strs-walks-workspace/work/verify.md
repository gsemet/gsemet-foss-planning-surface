# CR-703 verification: VERIFIED

Head: 89d5c90c056e687cc13608592151a4d805ad8aef

open: none (C1 to C15 proven; observations at the end, none fails a claim)

First pass, PR 844 (draft). Paths below: `W` = this work folder, `S` = `W/scratch/verifier` (local only).
All claims are judged at 89d5c90c056e687cc13608592151a4d805ad8aef (short: 89d5c90); base 5f1d5c26ac35be6b16622db01ec3e330406d22f8.
Owner amendments applied: a product bug found by a walk is fixed in the CR (C13); walks run by `test:walks` in visual-3.
Gate: none in chantier.yaml (`handoff CR-703`). Cited: log note "before push at 89d5c90c: just check (coder, same tree): pass",
`gh pr checks 844` all pass, heavy run 52150144559 success.

## Claims

C1 PASS (89d5c90). `python -I W/investigator/count.py` at base and head: all scopes 184 paths, without Tested by 158 -> 137 (21 fewer), without Accepted by 143 -> 124 (19 fewer); workspace 21 paths, 0 without either (base 21 and 19); exempt 0. Every workspace Tested by is in test/walks/workspace.test.ts, except WORK-007 S1 in test/security/installAndPackage.test.ts.

C2 PASS (89d5c90). `just requirements-chunks`, then `python -I W/verifier/c2.py out/requirements-chunks/workspace`: "pages 10, paths 21, paths lacking a file in either column 0"; links point at blob 89d5c90.

C3 PASS (89d5c90). Windows: `npm run compile && npm run bundle && STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`: tests 30, pass 30, fail 0, skipped 0, 20 workspace walks (S/walks.log). This ran a suite before CI citation because the CR adds it. CI, visual-3 log of run 52150144559: tests 30, pass 30, fail 0, skipped 0, "ci-visual: passed".

C4 PASS (89d5c90). `node W/verifier/c4.js <worktree>` breaks one path at a time in the compiled, gitignored out/ (src/ untouched), runs that walk alone, restores; `git status --short` empty afterwards. All 20 walks fail:

| Walk | Break (file) | Failure |
|---|---|---|
| 001 S1 | no lockEditorGroup (groupLock) | 2 !== 1 |
| 001 S2 | Studio tab flag true (activation) | label 'Studio · first.md' |
| 002 S1 | onActiveEditorChanged returns (hostEvents) | timeout: page to show Second |
| 002 S2 | refresh does nothing (activation) | timeout: new render |
| 003 S1 | document change dropped (activation) | timeout: typed text |
| 003 S2 | settings change dropped (activation) | timeout: line numbers |
| 004 S1 | overlay delay 600 s (pageLoadState) | timeout: pending overlay |
| 004 S2 | no setMissingSource (dependencyWatch) | timeout: Preview source missing |
| 005 S1 | visible ranges dropped (activation) | timeout: preview follows |
| 005 S2 | programmaticScroll returns (bundle preview.js) | timeout: paragraph 40 |
| 006 S1 | the CR's own fix removed (activation, restoredLine) | timeout: same place |
| 006 S2 | setViewPreference returns (workspaceChoices) | timeout: chosen zoom |
| 008 S1 | no diagnostics.clear (previewManager) | timeout: entry to leave Problems |
| 008 S2 | folder change dropped (activation) | timeout: restricted reads |
| 009 S1 | line + 9 (openInStudioAtLine) | timeout: line marked |
| 009 S2 | position 0 (studioAsText) | timeout: text editor at line |
| 009 S3 | no emitter.fire (editorJumps) | timeout: Found words |
| 009 S4 | migration not run (activation) | timeout: both associations |
| 010 S1 | pair sides swapped (sourceStudioPair) | timeout: text on one side |
| 010 S2 | anchorModeChanged returns (sourceStudioPair) | layout studio:b.md != studio:a.md |

The five required files of src/host-vscode/ each have a break. The PR holds the break table.

C5 PASS (89d5c90). `gh pr view 844`: the PR holds the table of window behaviours with a test each; `find test/integration -name <file>` resolves all 13 named files. See observation 1.

C6 PASS (89d5c90). grep for fromPage, postMessage, fireEvent, hook, recordForTests, ForTests, activation, manager, session over test/walks/workspace.test.ts, lifecycle-sync.acceptance.ts, reloadReading.ts, reloadPair.ts: only the header comment and `sessionStorage`; vscodeWindow.ts wires the page to the host as the product does. The later cases of realInput/previewWindow.ts `scenarioPreviewGroupLock` (marker only, as spec section 4 says) call test entry points; the path's own steps use real input. The PR gives the search.

C7 PASS (89d5c90). Run 52150144559, headSha 89d5c90: acceptance (lifecycle-sync) success 86 s, integration (1) 587 s, (2) 520 s, (3) 263 s success. Logs: lifecycle-sync names 11 STEPs (work-002-s1 to work-009-s3); integration names preview-group-lock, stock-coexistence, scroll-sync-suite, "PASS reading state over a reload: scrolled 1720, now 1718, section open", reload snapshots, source-studio-pair, open-at-line, open-at-line-studio, reverse-migration-suite (the other acceptances, by suite). ci.yml diff: lifecycle-sync in the matrix, limits 5 and 3 min kept, comment cites run 52125631064. The PR gives link and times.

C8 PASS (89d5c90). Looked at evidence/work-007-settings.png (run at 75e4e6b) and at the one from artifact e2e-acceptance-lifecycle-sync-attempt-1 of run 52150144559: same content, groups Preview, Editing, Frontmatter, Comments, PlantUML, 21 settings; no user name, no home folder.

C9 PASS (89d5c90). `git diff origin/main...HEAD` of the completed tests: assertions moved into functions or added, none removed. Artifacts of run 52150144559 hold reload captures r16-before-window-reload, r17-after-window-reload, r18-after-close-reopen and the r04 captures.

C10 PASS (89d5c90). count.py: 62 SwRS, 273 scenarios, unmarked 63 at base -> 0; markers naming no scenario: none. Sampled 003#S5 (host test) and 035#S1 (visual scenario). The PR holds the table and the corrected markers.

C11 PASS (89d5c90). CI static, static-unit, static-windows, static-windows-unit success (static log: "ci-static: passed", step security passed); note "before push at 89d5c90c: just check: pass". `git diff --stat origin/main...HEAD` holds no baseline file.

C12 PASS (89d5c90). `gh pr checks 844`: all pass. visual-3 5m25s (PR run) and 321 s (heavy run), under 540 s; static 240 s and static-windows 260 s in the heavy run. The PR gives before/after times and each walk's time (walk times labelled as from 75e4e6b).

C13 PASS as amended (89d5c90). `git diff --stat origin/main...HEAD -- src`: activation.ts (1 line) and scrollSync.ts (29), the WORK-006 S1 reload fix, with a test in test/session/lifeReq.requirements.test.ts, a CHANGELOG line and a mention in the PR; C4 row 006 S1 shows the walk fails without it. `acceptance_exemption: true` in the diff: 0.

C14 PASS (89d5c90). `node --test out/test/security/installAndPackage.test.js` (the CR adds this check): 3/3, prints the VSIX written by the run, "groups Preview, Editing, Frontmatter, Comments, PlantUML, 21 settings". Artifacts reports-static-attempt-1 and reports-static-windows-attempt-1: security.log, the static one shows the same test passed with that line. The test asserts it throws on reordered groups, a setting with no default and one with no description.

C15 PASS (89d5c90). justfile runs `test:walks` in ci-visual part 3 only; `test:breakout` lists no test/walks file; test/build/test_workflows.py PART_3_CALLS checks it (passed in CI); "walk WORK-" appears in the visual-3 log and in none of visual, visual-2, visual-4, static, integration, acceptance.

## Observations (no verdict)

1. test/walks/vscodeWindow.ts: `run` (palette command), `moveCursor` and `scrollEditor` carry no comment naming a real-window test (spec section 1), and the PR table has no row for a palette command or a cursor move. The behaviours are ordinary and used by real-window tests; a comment each would close it.
2. Walk 006 S2 stays green when only the workspaceState write is lost (`this.storage?.update` made a no-op): the host keeps the choice in memory within the session. It fails when the host keeps nothing.
3. PR body, not judged in a full pass: "Changelog: no user-facing change" is checked although the CHANGELOG has the fix line, and "Judged at 75e4e6b" heads the evidence tables. For the description pass.
