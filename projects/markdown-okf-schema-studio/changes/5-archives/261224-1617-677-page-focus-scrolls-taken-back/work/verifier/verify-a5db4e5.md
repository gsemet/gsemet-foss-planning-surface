# CR-677 verification (batch-16)

Result: VERIFIED. C1 to C10 are proven at the pushed head of PR 800.
Head: a5db4e55e4b0d6f50fa705dd29d338fbbafb5664
Base: 2ad92058611a341eb5c810e127b5763cb5f01bc6
open: none

## Setup

All claims are judged at a5db4e5. "base" is 2ad92058: its `src/` compiled in `out/verifier-base/` with the head's `test/` over it (removed afterwards).
Chromium 160.0.8195.19, headless, Windows, loaded machine. No test timed out in my runs.
`$W` below is `work/verifier/`. `git rev-parse HEAD` = a5db4e55e4b0d6f50fa705dd29d338fbbafb5664 and `git status --short` is empty after the runs.

Gates, cited and not rerun:
- `work/check-a5db4e5.log`, first line `check: format passed (1.3 s)`: `requirements-lint passed (499.5 s)`, `unit passed (1161.9 s)`, `contracts passed`, `security passed`, last lines `check: passed`, `exit 0`.
- `handoff CR-677`: `before first push at a5db4e5: just check: pass`; PR 800 head a5db4e5.
- `gh pr checks 800`: checks, static, static-unit, static-windows, static-windows-unit, security, embed, equality 1-4, visual 1-4, visual-scope, viewer-graph, report pass; the real VS Code jobs are skipped on a pull request. `gh run view 51610345111`: headSha a5db4e5..., completed, success.

Way out (the CR adds tests and changes `scrollProbe.ts`, which two Chromium files use): I ran the new tests on base, the two Chromium files at head and the two C5 tests 10 times. Nothing else of the suite.

## Claims

C1 VERIFIED (a5db4e5). `evidence/c1-focus-run.md` names commit 2ad92058, Chromium 160.0.8195.19 and `evidence/focus-run.cjs`. `git grep -nE "\.focus(\?\.)?\(" 2ad92058 -- src/page`: 82 lines, each call in the table. My own base probe (`$W/probe-all.md`) agrees on radio, list, tabs, Shift+Tab, Reply, find bar close and dialog close.

C2 VERIFIED (a5db4e5). `grep -rnE "\.focus(\?\.)?\(" src/page`: 75 lines, 53 with `preventScroll`, 22 without; each is in `evidence/c2-calls.md`. `git diff -U0 2ad92058 a5db4e55 -- src`: the only focus lines changed are radio, the list helper (8 former calls), Shift+Tab, Reply and tabs (now through `ownScroll`), and the two closing calls, `findBar.ts:651` and `hostDialogs.ts:101` (now `preventScroll`). No call that does not move was changed. I reran `evidence/focus-run.cjs` at head (`$W/focus-run-head.md`): every moving row is a changed `ownScroll` call, "taken back: no"; the unchanged calls and both `preventScroll` closings show "moves: no".
Wording only: `c2-calls.md` gives `codeCopy.ts:221` for Tab to the button; it is line 220 at head.

C3 VERIFIED (a5db4e5). New tests on base (`$W/new-tests-on-base.log`): `tests 80, pass 60, fail 20`. 12 of the 20 are the C3 tests, one per changed call with a height change (list: opening, new item, Add item, removing, moving, dropping, drag end, Backspace; radio; Shift+Tab; Reply; tab set), each on "the page stays where the action put it". At head they pass (`unit passed` in the check log, static-unit green).

C4 VERIFIED (a5db4e5). Probe, element already in view: radio 425 -> 425, tab set 632 -> 632, new list item 960 -> 960, nothing reported; with a height change the anchor is re-applied (425 -> 400, the option stays at 402 on screen; 632 -> 596), the same on base and head. The second-height-change test with the list open fails on base and passes at head; the in-view test passes on both, as the evidence says.

C5 VERIFIED (a5db4e5). `node $W/runs.cjs 1 10` (the two tests by name, `STUDIO_REQUIRE_CHROMIUM=1`): 10 of 10 runs `pass 2, fail 0`, 0 missed windows, 4.7 to 16.8 s. On base both fail: list input at -838..-806, page 1154; radio option at -202..-188, page 550. `node $W/runs.cjs files`: ownScrollInChromium `pass 9, fail 0`, 15.2 s (base had 3 tests in that file). The coder's before and after times are in `evidence/c3-c10-tests.md`.

C6 VERIFIED (a5db4e5). `git diff --numstat 2ad92058 a5db4e55 -- test`: hostDialogs +18/-0, findBar +19/-0, ownScroll +258/-6, ownScrollInChromium +239/-2, scrollProbe +7/-5. The removed lines (`git diff -U0 ... -- test`) are imports, header comments and `scrollProbe` signatures: no assertion line. ownScroll, runtimeScroll, findBar, runtimeFindFromBlockEditor and hostDialogs pass in `unit`; my Chromium runs: ownScrollInChromium 9/0, readerScrollInChromium 3/0.

C7 VERIFIED (a5db4e5). `requirements-lint passed` and `check: passed` in `work/check-a5db4e5.log`, then PR CI green at the same commit (run 51610345111, success).

C8 VERIFIED (a5db4e5). Probe, real Escape and Close button: base 1543 -> 41, match out of the window; head 1543 -> 1543, match at 289..311, bar closed, the block has the focus, 0 messages posted (base 1). With a height change in the frame: base and head 1543 -> 1507 (same content kept), match in the window. Reader scrolled to 800 then Escape: base -> 41, head stays 800. The first Chromium test fails on base ("the page stays at 1543, not 41"); the second passes on base, as the evidence says.

C9 VERIFIED (a5db4e5). Probe, focused block out of the window, `previewConfirm` closed by Cancel, Escape, the answer, or replaced then Cancel: base 1500 -> 41; head 1500 -> 1500, focus given back, no dialog left. Both Chromium tests fail on base ("1500, not 41") and pass at head (9/0).

C10 VERIFIED (a5db4e5). The tests "Escape and the Close button give the focus back without scrolling to what takes it" and "an answer and Escape give the focus back without scrolling to what takes it" fail on base and pass at head (`unit passed`); the source passes `{ preventScroll: true }` at `findBar.ts` close and `hostDialogs.ts:101`.

## With a height change in the same frame (scrollY before -> after)

| action | base | head |
|---|---|---|
| radio ArrowDown, group taller than the window | 575 -> 550, option out, not reported | 575 -> 55, in window, reported |
| radio End | 575 -> 550, out, not reported | 575 -> 987, in window, reported |
| list, Enter in an item | 1500 -> 1154, out, not reported | 1500 -> 32, in window, reported |
| list, Add item | 2300 -> 1954, out, not reported | 2300 -> 1277, in window, reported |
| tab set ArrowRight, short panels, bar above | 1332 -> 1332, out | 1332 -> 549, in window, reported |
| Shift+Tab from Copy | 1529 -> 1493, block partly in, not reported | 1529 -> 1337, reported |
| Reply pressed empty | 1041 -> 1005, field out, not reported | 1041 -> 664, in window, reported |

Observation, within the specification: Enter in a list item with 347 px lost above in the same frame: the new item is out of the window when it is focused, so head scrolls to it (960 -> 566, reported); base leaves it where it was on screen (960 -> 614).

## Images

Pairs and how to reproduce them: `work/verifier/evidence/before-after.md`. I opened all 8 images: made-up page content only, no username, no home folder path; each shows what its pair says. The PR body carries no image.
