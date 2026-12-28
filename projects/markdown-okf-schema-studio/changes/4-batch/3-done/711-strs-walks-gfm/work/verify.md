# CR-711 verification: VERIFIED

Head: ea03dd805c71f216b8ede60a1b3d13eb2f07a8aa

open: none

PR 851, base 1b846272 (= origin/main = merge base). Full pass; the PR's description is not judged.
Heavy run 52214443429 is red on `acceptance (lifecycle-sync)` only, outside C6 and outside this change (see Notes).

## Claims (all judged at ea03dd805c71f216b8ede60a1b3d13eb2f07a8aa)

C1: PASS. Own count over the declared paths, base 1b846272 then head: `python verifier/counts.py 1b846272 ea03dd80`.
- GFM: 5 paths. Base 0 walked and 0 accepted; head 5 with `@tests_req` under test/walks/ and 5 with `@accepts_req`.
- All scopes: without "Tested by" 137 to 133 (4 fewer); without "Accepted by" 131 to 126 (5 fewer).

C2: PASS, on the trace data. `just requirements-report` (exit 0, `git status --short` empty after it), requirements-trace.json:
- validation_tests: GFM-001 and GFM-003 = test/walks/gfm.test.ts; GFM-002 = test/walks/trust.test.ts.
- accepted: GFM-001 = code-blocks.acceptance.ts; GFM-003 = gfm.acceptance.ts; GFM-002 = trust-security.acceptance.ts.
- scenario_markers carry both `tests` and `accepts` for each of GFM-001 S1, S2, GFM-002 S1, GFM-003 S1, S2.

C3: PASS. Running the walks here falls under "the CR adds what the check covers".
- Windows, CR worktree: `STUDIO_REQUIRE_CHROMIUM=1 npm run test:walks`: exit 0, tests 34, pass 34, fail 0, skipped 0, 80.8 s (scratch/v-walks.log).
- CI, job visual-3 (161461272009, run 52213039407): tests 34, pass 34, skipped 0; the four GFM walks and the Copy button walk are listed as passed.

C4: PASS. Own detached worktree at the head, `python verifier/breaks.py`, then gfm and trust walks. All six breaks were applied, none committed.
- Set a: codeCopy drops the final newline; bareAddresses drops the web link; highlight gives no "addition" class; mystTables sets colSpan = 1. Exit 1, 13 tests, 4 fail:
  - GFM-001 S2: `the line "+retries: 3" has no tint`.
  - GFM-003 S1: `the bare address is not a link`.
  - GFM-003 S2: `the header cell does not span its two columns`.
  - Copy walk (GFM-002 S1): clipboard deepEqual, final newline missing.
- Set b: mystGithubAlerts knows NOTED, not NOTE; highlight leaves lines plain. 4 gfm walks, 2 fail:
  - GFM-001 S1: `the keyword, string, number and comment are not four colours`.
  - GFM-003 S2: `the panel is not titled Note`.
- So each of the 5 walks failed under a break of its path. Logs scratch/v-break-a.log, v-break-b.log.

C5: PASS. `grep -nE "postMessage|__[A-Za-z]|testHook|test-hook|dispatch(Event)?\(|\.handle\(|controller|session|executeCommand|sendRequest|fake|getActivePreviewForTests|ForTests"` over gfm.test.ts, gfmReading.ts, gfm.acceptance.ts, code-blocks.acceptance.ts: no match (exit 1). The same search on the lines added to trust.test.ts and trust-security.acceptance.ts: no match (exit 1).

C6: PASS. `gh run view 52214443429` (headSha ea03dd80):
- acceptance (code-blocks) success, job 56 s: steps gfm-001-s1-highlighted-code 2641 ms, gfm-001-s2-diff 1582 ms.
- acceptance (gfm) success, job 61 s: gfm-003-s1-link-and-table 2633 ms, gfm-003-s2-alert-and-raw-table 1653 ms.
- acceptance (trust-security) success, job 99 s: trust-009-s1-page-message 2520 ms. This is the completed walk that carries GFM-002 S1 (the spec completes it in place); its step id does not say GFM-002.
- Limits 5 min (job) and 3 min (step) come from base commit ce3cc480, so the spec's 30 and 20 do not apply; this diff only adds the two shards to the matrix.

C7: PASS. `git diff HEAD~1 HEAD -- test/walks/trust.test.ts test/integration/acceptance/trust-security.acceptance.ts`: the only removed lines are one comment line and `deepEqual(walk.host.clipboard, [...])`, written again with the same value as `[code]` (line 119). The TRUST-004 S1 markers stay.

C8: PASS. The diff of scenarioDefinitions1.ts and 2.ts is marker comments only; the one StRS marker under test/visual (scenarioDefinitions2.ts:789 at base) is gone. PR job visual 161461271994: `passed: gfm/v02-…`, `gfm/v03-…`, `gfm/v04-…`. scenarioAssertions.ts only gains markers and a stronger table-alignment check.

C9: PASS. `verifier/counts.py`: base 18 live GFM SwRS, 103 scenarios, 25 unmarked (the spec's list); head 0 unmarked, no marker naming no live scenario. GFM-015 S2 = alertTitle.test.ts:160; GFM-009 S4 = gfmLayoutInChromium.test.ts:101. The marker corrections of spec section 5 are in the diff.
- GFM-009 S3, S4, S5 as corrected match the product: `node --test verifier/diffpanel.probe.js` on the bench, pass 1/1. Dark background on: 1 px border, 4 px corners, for a top-level, a list and an admonition block. Off: no border, 0 radius. Forced colours: addition = system Highlight, deletion = system Mark.

C10: PASS.
- Walks: 34 pass, 0 skipped (CI visual-3). Breakout with gfmLayoutInChromium: CI job visual, 154 pass, 0 skipped, its three tests listed.
- The 21 unit and security test files the CR changes or adds, run here: 421 tests, 421 pass, 0 skipped (scratch/v-unit-changed.log); CI static-unit 161461142247 `unit passed`.
- No skip condition in the changed tests. Scenarios marked only under test/visual (001 S6, 005 S3, 008 S3) run in the visual jobs, green at the head. Acceptance steps all done (C6).

C11: PASS. Each note of section 7 against its test:
- GFM-002: previewStylesGutter.test.ts:371 is the "K1" test (the base note named a file without it); the column-wide identifier is in gfmLayoutInChromium.test.ts:54.
- GFM-007: highlight.test.ts:137 "an unknown named reference is shown as written".
- GFM-017: rawHtmlTables.test.ts reads spans 999, 1000 and 0, and an unknown tag and a comment; html-policy.test.ts:438 reads the colour grammar.

C12: PASS.
- CI static 161461142471 at the head: `check-markers passed`, `requirements-lint passed`, `check: passed`; static-unit `unit passed`.
- `before first push at ea03dd80: just check: unit failed once (mermaidCompact edge-label theme, under load; 10/10 alone x3), every other step pass` and `just unit: pass (8781, 0 fail)` (`handoff CR-711`).
- No baseline file in `git diff --name-only HEAD~1 HEAD`.

C13: PASS. `gh pr checks 851` at ea03dd80: all pass, heavy jobs skipped.
- visual-3: 332 s on the PR run (52213039407), 303 s on main at base (52164199037), 312 s in the heavy run. All under 540 s.
- Walk times from the PR log: python block 2080 ms, diff 476 ms, pasted address 617 ms, alert and raw table 588 ms, Copy button 2578 ms; all 34 walks 44.9 s.

C14: PASS. `git diff --name-only HEAD~1 HEAD -- src requirements/tiers/strs`: 0 files. No StRS with `acceptance_exemption: true`.

## Images

verifier/evidence/diff-dark-background-on.png, diff-forced-colours.png, diff-dark-background-off.png (the GFM-009 probe), each opened: made-up diff text and the toolbar only, no username or home folder. PR 851 carries no image. No visible product change, so no before and after pair.

## Notes for the Driver (no effect on the verdict)

- Heavy run: `acceptance (lifecycle-sync)` failed at work-002-s2-refresh, "Timed out waiting for the text editor to hold the keyboard", which also fails `report` and `checks`. The CR changes no file of src/ and nothing that group loads; it passed on main at the base (run 52164199037). Every other heavy job passed.
- For the description pass: C4, C5, C6, C9 and C13 ask the pull request to give content (break table, search, run link with times and limits, table of the 25, times). The posted body showed none of the terms searched for (break files, run id, visual-3) when this pass ran.
- The report's stakeholder coverage still shows GFM-001 "missing": its derived_by lists the deprecated SwRS-MDOKFSTUDIO-GFM-012, which has no test. The CR changes no StRS; worth a follow-up before the coverage mode switches.
