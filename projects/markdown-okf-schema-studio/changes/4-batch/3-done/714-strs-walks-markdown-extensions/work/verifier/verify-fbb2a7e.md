# CR-714 verification

Result: VERIFIED (C1 to C17 hold at this head)
Head: fbb2a7e26438e01c18af4755956d9286a991c6a0
PR: 852, base main at f341e193; PR run 52267001206 and heavy run 52267279861 green at this head
open: none
Left to the closing's check, not judged here: the PR's description (times, run link, filled boxes)

## Claims, all judged at fbb2a7e

Paths below are relative to the work folder. `just compile`-level build first: `npm run compile; npm run bundle`.

C1: PASS. `python verifier/counts.py <worktree> <spec>` (verifier/counts.log).
    Base f341e19: 184 paths, without Tested by 133, without Accepted by 119. Head: 184, 131, 118.
    markdown-extensions paths 2 (MDEXT-001#S1, MDEXT-002#S1): 2 with tests_req in test/walks/, 2 with accepts_req.

C2: PASS. `just requirements-chunks` (exit 0), then `node verifier/read-pages.cjs` in Chromium (verifier/pages.log).
    MDEXT-001 page: "Tested by 1 test/walks/markdown-extensions.test.ts", "Accepted by 1 test/integration/acceptance/gfm.acceptance.ts".
    MDEXT-002 page: "Tested by 1 test/walks/markdown-extensions.test.ts", "Accepted by 1 test/integration/radioChoice.test.ts".
    Images verifier/evidence/StRS-MDOKFSTUDIO-MDEXT-00{1,2}.png opened: no user name, no home folder (bare chunks, without the site's style).

C3: PASS. `$env:STUDIO_REQUIRE_CHROMIUM='1'; npm run test:walks` on Windows: exit 0, tests 36, pass 36, fail 0, skipped 0 (verifier/walks.log); both new walks pass (2084 ms, 487 ms).
    CI, heavy run, job visual-3: `node scripts/node-test.mjs walks "out/test/walks/*.test.js"`, both new walks pass, tests 36, pass 36, skipped 0.

C4: PASS. All five breaks redone here, on the compiled output (out/, git-ignored), no source file edited; then restored (cmp equal), walks rerun 2/2 pass (verifier/walks-restored.log), `git status --porcelain` empty.
    html-sanitizer (background kept): MDEXT-001 "the second span keeps more than its safe colour"; sourceEdits (ownUndoStep dropped): MDEXT-002 "the change was not asked as its own undo step" (verifier/walks-broken.log).
    mystGithubAlerts (Important removed): MDEXT-001 timeout on `.admonition` nth(2); checkboxes in bundle/preview.js (first option posted): MDEXT-002 "Timed out after 30000 ms waiting for the document to hold the new choice" (verifier/walks-broken-2.log).
    spanColors in bundle/preview.js (colour only): MDEXT-001 "the first span has not exactly the colour and background written", MDEXT-002 still passes (verifier/walks-broken-3.log).

C5: PASS. `grep -nE "postMessage|__[A-Za-z]|testHook|test-hook|ForTests|dispatch(Event)?\(|\.handle\(|controller|session|executeCommand|sendRequest|fake|receiveMessage|onDidReceive|router|addInitScript|exposeFunction|\.evaluate\("` over the walk file, the shared reading and gfm.acceptance.ts: 4 hits, none an act on the product:
    two `.evaluate` reads (focus; DOM and computed styles), `__dirname`, and the recorder's own `fetch` made on purpose. The bench addition `appliedEdits()` is a reading.
    test/integration/radioChoice.test.ts (unchanged but two comments): `__radioToggleWatch` is a passive MutationObserver; `disposeActivePreviewForTests` is teardown; neither makes a step of the path.

C6: PASS. Walks print coloured rgb(176, 0, 32) on rgb(255, 243, 205), guarded rgb(26, 127, 55) on rgba(0, 0, 0, 0): bench (verifier/walks.log, visual-3) and real VS Code (heavy run, job acceptance (gfm)).
    Both walks assert no request to example.invalid, then that the request made on purpose is recorded; both pass.
    Limit, not a failure: the acceptance sends its probe from the workbench page, not from the preview frame.

C7: PASS. Code: `assert.equal(walk.documentText(), chosen)` with two replacements on two lines (( ) on option 1, (x) on option 3), `appliedEdits().length` 1, `options.ownUndoStep` true. Walk passes (C3); fails with ownUndoStep dropped (C4).

C8: PASS. `gh run view 52267279861`: success, headSha fbb2a7e; acceptance (gfm), integration (1), (2), (3) success.
    Log ci-52267279861-full.log: "STEP done: mdext-001-s1-bold-alerts-and-colours (2084 ms)" in acceptance (gfm), "STEP done: radio-choice (2925 ms)" in integration (1). Job acceptance (gfm) 62 s (limit 5 min).

C9: PASS. evidence/mdext-001-s1-preview-ci.png has the sha256 of the run's artifact gfm/acceptance/gfm/mdext-001-s1.png (57cca420...; manifest revision fbb2a7e, dirty false).
    Opened: three panels (Note, Important, Warning, three accents) and the two coloured spans; no user name, no home folder. evidence/mdext-001-s1-preview.png (local shot) opened too: clean.

C10: PASS. `git diff origin/main...HEAD`: radioChoice.test.ts +2 comment lines, checkboxToggle.test.ts +1 comment line, nothing else.
    Heavy log, integration (1): "PASS checkbox screenshot: gfm/r01..r04".

C11: PASS. verifier/counts.log: 6 SwRS, 22 scenarios, 0 with no marker. Diff read against the spec's section 4: every listed marker correction is applied; the marker of "a radio marker starts a list item..." moved with its test from radioSelect.test.ts to radioGroups.test.ts, test body unchanged.

C12: PASS. alertTitle.test.ts renders `**note**` and `**WARNING**` and checks title and body. unit-4d591a0.log:2654 "✔ a bold marker alone on its line gives the admonition of its type, whatever its letter case" (tree of 4d591a0 = tree of fbb2a7e: 4f231126); job static-unit green at head.

C13: PASS. verifier/counts.log: Main paths of MDEXT-001 == fenced block of section 5 (True, 757 characters, 9 lines, 4 SwRS citations). The built page shows steps 1, 2, 3 (C2 image).
    `just requirements-lint`: exit 0, "0 errors", "main paths: 108 StRS checked, 749 SwRS citations, all valid" (verifier/requirements-lint.log); MDEXT-001 is the only StRS changed, so its 4 are counted.

C14: PASS. `gh pr view 852`: body holds "Approved requirements changed", MDEXT-001, before ("the section was empty"), after (the text), "The owner agreed to this text, word for word, on 2026-12-26", and "Please review this text".
    No GitHub review request is set: the PR's author is the owner's own account. Log entry names walks-markdown-extensions-Q1 and 2026-12-26; approved_at 2026-12-28T05:21:43+01:00, approved_by unchanged.

C15: PASS. Driver's note "before first push at 4d591a0: just check" (check-4d591a0.log, first line "check: format passed (0.4 s)"): every step passed, check-markers and requirements-lint included, except unit (one timeout); unit-4d591a0.log: tests 9020, pass 9001, fail 0. Same tree as fbb2a7e.
    Jobs static, static-unit, static-windows, static-windows-unit, security green at head (PR run). The diff holds no baseline file.

C16: PASS. PR run 52267001206 at fbb2a7e: success, no failed job. visual-3: 293 s on main at f341e19 (run 52261775744), 329 s in the PR run, 310 s in the heavy run; under 540 s. Walk times in CI: 1.08 s and 0.54 s.
    The PR's text of these times is the closing's check.

C17: PASS. verifier/counts.log: files under src/ none; StRS changed: MDEXT-001 only; `acceptance_exemption: true` none. mystFeatures.test.ts 1496 lines.

## Notes

- Gate: no long gate was run; the project's completion rule is the green PR CI at the head (C16).
- No background task started. Only build output under out/ was written in the worktree; `git status` is clean.
- Seen while reading, for whoever posts the description (not judged): the draft says "verification notes of four requirements"; the diff corrects five (MDEXT-002 to MDEXT-006). The body on the forge still cites 6e39056.
