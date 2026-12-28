# CR-723 verification

Result: VERIFIED. C1 to C5 and the S9 row of the specification are met at the pushed head (PR 866).
Head: 4a0406b66b98317f2b1cbb25eaa05bb3b0a031da
open: none

Base for every "before": `68d0e1045010882f313f5ce72fad5379985dcfa8` (`origin/main`). All claims judged at
`4a0406b`. `git ls-remote origin` and `gh pr view 866` give the same head; the worktree was clean.
Files named below are in `verifier/evidence/`.

## Claims

C1: met. 4a0406b.
`node --test --test-reporter=spec out/test/page/modules/findBar.test.js out/test/page/ownScroll.test.js`
(`out/` built after the head commit): 97 tests, 97 pass, 0 fail (`head-tests.txt`), among them "a Replace all that
changes nothing makes the first match current" (same text and `$&`: "1 of 3", first range painted, note
"Replaced 3 matches"). Same tests with the base `findBar.ts` (a copy under `out/`, no source edited): 93 pass,
4 fail, this one with `actual: '2 of 3', expected: '1 of 3'` (`base-tests.txt`).
Real flow (`probe-head.txt`): "2 of 3" then Replace all gives `1 of 3`, painted "zebra one.", "Replaced 3 matches",
0 text changes, for the same text and for `$&` with the regex option; Enter then gives "2 of 3". Base
(`probe-base.txt`): stays "2 of 3", painted "zebra two.".

C2: met. 4a0406b.
Head run above: "a Replace all that changes nothing, answered after the reader moved, keeps their match" passes. It
passes on the base too (a guard, as expected). Real flow, Replace all and Next in one task, the note still
"Replacing..." at the move: after the answer "3 of 3", painted "zebra three.", for the same text and for `$&`.

C3: met. 4a0406b.
Head run: "goes to the first match without moving the page" (scroll position kept and no report) and "leaves the
folded section of the first match folded" pass; both fail on the base (`'2 of 2'` for `'1 of 2'`).
They do see a move: with `else showCurrent(false)` in place of the fix (scratch copy), both fail: `actual: 0,
expected: 435` and "the section stays folded" (`mutant-showcurrent.txt`).
Real flow, first match out of view: `scrollTop` 1284 before and after Replace all. Folded: `foldedSections` 1,
`hiddenBlocks` 1 before and after, `scrollTop` 0 both times. The reports of a position are proved by the harness
test only.

C4: met. 4a0406b.
The test "after a Replace all that changes nothing, a later update neither scrolls nor changes the current match",
read at both revisions, differs by one line: `"2 of 2"` becomes `"1 of 2"`; `assertNotMoved` stays. It passes at
the head and fails on the base. `git diff --numstat origin/main...HEAD` on `test/`: 32 and 43 lines added, 0
removed, so no other assertion changed. Real flow, a later content update: count and `scrollTop` kept.

C5: met. 4a0406b.
`gh pr view 866`: every job that ran is SUCCESS (static, static-unit, static-windows, static-windows-unit,
security, visual 1 to 4, equality 1 to 4, viewer-graph, embed, checks); integration, acceptance, stress and perf
are SKIPPED on a pull request. CI run 52358775806 for this SHA: success. Driver's note: "before first push at
4a0406b: just check: pass" (`work/just-check.log`, last line "check: passed"). No long gate pass exists
(`chantier handoff CR-723`: box unchecked). No check was run again here.

## S9 row and the specification's behaviour table (4a0406b)

- S9: `SwRS-MDOKFSTUDIO-PREVIEW-042` (`req_lifecycle: proposed`) says the Replace all row includes one that leaves
  the source as it is, the first match current as soon as the answer comes, no folded section opened; a
  verification note names the new tests. Each of the four new or changed tests is under `@tests_req ...#S9` (diff).
  `requirements/tiers/log.md` has the dated entry, `CHANGELOG.md` one `fix:` line under Unreleased. The row's
  behaviour is what C1 to C4 show.
- Typing, an option or the bar reopened before the answer: the answer moves nothing. Real flow (`probe-row3.txt`):
  Replace all, the action, Next, all in one task: "2 of 3" after the answer in the three cases.
- Replace all that changes something, a refused one, Replace by the same text: the diff touches only the
  `unchanged` branch of `moveOn`, where Replace keeps `(from + 1) % length` and `showCurrent(true)`; the existing
  tests of these cases are among the 97 passing.

## Look

Eight screenshots opened (`before-after.md` lists the pairs): no username or home folder in any; each shows its
claim (count, painted match or folded section). Text logs: paths replaced by `<repo>`.

## Notes

- The change can be seen. The pairs are here for the PR's description; its posted text was not judged in this pass.
- Real VS Code was not run (memory limit, and the CI skips it on a pull request).
- No background task was started; the probe's build folders (`out/verify-base`, `out/embed`) are removed.
