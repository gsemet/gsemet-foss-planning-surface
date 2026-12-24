# CR-679 verification

Result: VERIFIED

Head: 8765e1edb349ccc66c6c0b821f6236525d5f8ff8

open: none

## How it was checked

All claims are judged at 8765e1ed; the base is e3d70802. Before is a detached worktree of the base (removed at the end) with the head's five test files copied in and nothing else changed. The head was rebuilt first (`npm run compile`, `bundle`, `bundle:web-host`, each exit 0).

Targeted tests, `requirements-lint` and the window test were run here because the CR adds or changes what they cover. The test suite and `just check` were not run.

Evidence is in `verifier/evidence/` (see `before-after.md`).

## Claims

C1: met. 8765e1ed. `STUDIO_REQUIRE_CHROMIUM=1 node scripts/node-test.mjs breakout out/test/host-web/findReplaceInChromium.test.js`: head 7 tests, 7 pass, 0 skipped, exit 0; base 7 tests, 0 pass, 7 fail, exit 1. By Enter and by the button, base shows `count '1 of 2', paragraph 'zebra two.', inWindow false`. The file is in `test:breakout` (package.json) and in the list of `test/build/test_workflows.py` (diff e3d70802..8765e1ed).

C2: met. 8765e1ed. Same run. "a replacement that matches the query again shows the next match" and "Replace unfolds the section that holds the next match and shows it" pass at head; on base both have the right count and `inWindow false`.

C3: met. 8765e1ed. `node scripts/node-test.mjs breakout out/test/page/ownScroll.test.js out/test/page/modules/findBar.test.js out/test/session/findReplace.test.js out/test/page/ownScrollInChromium.test.js`: head 99 tests, 99 pass, 0 skipped. Same command without the last file on base: 90 tests, 72 pass, 18 fail, among them "after Replace, the next match is shown over the anchor of the new render, and reported once" and "the next match after Replace stays in view when the height of the page changes just after".

C4: met. 8765e1ed. Same two runs. Pass on base and on head: already in view, refused replacement, no match left, bar closed before the new content, Replace all with matches left, and "a search run again for a content update leaves the reading place to the anchor". The diff removes no assertion from it.

C5: met. 8765e1ed. Same two runs. "after a Replace by the same text, a later update neither scrolls nor changes the current match" and "after a Replace all that changes nothing, ..." pass at head and fail on base.

C6: met. 8765e1ed. `STUDIO_REAL_INPUT_SCENARIO=find-in-preview node out/test/integration/run-tests.js --trusted-only`, a real VS Code window on Windows. Head: `STEP done: find-in-preview (10349 ms)`, exit 0. Base sources with the same test: fail, exit 1: `Timed out waiting for 1 of 2 on "zebra two." in the window. State: {"count":"1 of 2","paragraph":"zebra two.","inWindow":false}`. The step reverts and closes its own document (diff, `finally`). The heavy CI run 51650423142 was not waited for.

C7: met. 8765e1ed. The head run of C3 includes `ownScroll.test.js`, `ownScrollInChromium.test.js` and `findBar.test.js`, all pass. `git diff e3d70802 8765e1ed -- test` removes no assertion in them: the removed lines are setup signatures (`findBar.test.ts` gains a `revision` hook, `findReplace.test.ts` a `text` option, `findInPreview.test.ts` a `shown` document) and, in `test_workflows.py`, the file list that gains `findReplaceInChromium` (C1).

C8: met. 8765e1ed. `just requirements-lint` run here: exit 0, 108 StRS and 743 SwRS citations valid; its 2 title-length warnings are EDIT-139 and EDIT-140, not this CR's. `just check`: Driver's note "before first push at 8765e1e: just check: pass" (`conflict-resolver/conflicts.md`: exit 0, 1527.2 s), not rerun. `gh pr checks 802` at head 8765e1ed (run 51650298270): every job that ran passes (static, static-unit, static-windows, static-windows-unit, visual 1-4, equality 1-4, security, embed, viewer-graph, checks, report); the heavy jobs are skipped on a pull request.

C9: met. 8765e1ed. Chromium run of C1: replacing the last match by "horse" and by "big zebra" makes the first one current and in the window; both fail on base (`'2 of 2'` on "zebra two.", `'3 of 3'` on "big zebra three."). `findBar.test.js`: "replacing the last match makes the first one current" fails on base, passes at head; "the only match, replaced by a text that still matches, stays current" passes on both (unchanged behaviour).

C10: met. 8765e1ed. Chromium run of C1: "a Replace by the same text shows the next match, after the last the first, and writes nothing" passes at head, fails on base (`'1 of 3'` instead of `'2 of 3'`). `findBar.test.js`: the `$&` test fails on base, passes at head; the wrapped line break test passes on both. `findReplace.test.js`: "a replacement that leaves the source as it is writes nothing and says so" fails on base, passes at head; it replaces the page test, as the specification allows.

## Probe beyond the named tests

`verifier/probe.cjs <worktree>`, embedded Studio in Chromium, 8765e1ed against e3d70802.

- Next match in a table scrolled sideways: head `count "1 of 1", match "zebra far", inWindow true, boxScrollLeft 3152`; base same box scroll but `inWindow false, top 1638`.
- Replace all by the same text with the second of three matches current: head and base both stay `2 of 3`, note "Replaced 3 matches", 0 changes. This is today's behaviour, unchanged. The S9 row "Replace all, with or without matches left ... the first match left is current" does not say this case (no new content, the current match stays). The PR body lists it under Known gaps; no evidence claim depends on it.
