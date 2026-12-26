# CR-682, description check of PR 807: VERIFIED

Head: 0a076aa77e3a522374d22c4dfd48b3b1a6be79e0

open: none

Wording: 7 items, at the end of this file. None changes the verdict.
Judged: the posted body only (`gh pr view 807 --json body`), against the diff at the head and `verify.md`.

## Checks, all at 0a076aa

D1, head and CI: PASS. `gh pr view 807 --json headRefOid,isDraft,statusCheckRollup`: head 0a076aa7, draft, every check
SUCCESS or SKIPPED (CI run 51861017048). `git -C <worktree> status --porcelain`: empty; merge base with `origin/main`
c1884361.

D2, posted text and rendering: PASS. The posted body equals `work/pr-body.md` and `work/scratch/pr-body.checked-1.md`
but for one trailing newline (`diff`). The 15 table lines have 3 cells each; no raw HTML, no `STALE`, no `UNVERIFIED`
marker (grep, no match); no image. `node work/verifier/mermaid-check.cjs <pr-body.md> <worktree>`: `block 1: rendered,
8 nodes`, `mermaid blocks: 1`.

D3, diff: PASS. Read `git diff origin/main...HEAD` for `scripts`, `requirements` and `test/*`. Each "Changes" bullet is
there: processor time with both times and the same limits; mocked clock or state; host tests wait; `renderEnded` gives
one patch; `holdClock` in exactly 3 `studioLine` tests (`PENDING_LINE_WINDOW_MS = 5000`); `checkDisplayed` waits for
highlights and the site build uses it; `testSteps.ts` new; `node-test.mjs` `timedCommand`; a disconnected browser is
replaced; `GFM-013` and `REVIEW-021` say processor time. No `src/` change. Host tests: the assertions left after
`settle()` alone expect nothing or answer an awaited message.

D4, stated figures: PASS.
- About 90 s: three negative cases, `test/site/cfmSpec.browser.test.ts` lines 236-238, `CAPTURE_TIMEOUT_MS = 30_000`;
  `c6-late-head.log` `duration_ms 103942`.
- "well under a second" still in `SwRS-MDOKFSTUDIO-DIAG-048.md:64` and `TRUST-009.md:115`.
- Margin 8 times: `awk` on `work/scratch/cpu-loaded.log`, smallest 3000 ms limit over 375 ms.
- Stall: `3-done/676-*/work/gates/rerun-studio-math.log`, three timeouts at 180000 ms.
- Table rows: `verify.md` C9 and C12, `coder/r1.md` and `r2.md`; `load-rows9-10.log`, `eq-*.log` (slowest 8619 ms).
- Byte order mark on a made page: `node work/verifier/bom-made-page.cjs <worktree> <scratch>`: without the mark
  `windows-1252`, `Ã©tÃ©`; with it `UTF-8`, `été`.

D5, checked boxes: PASS. `$CHANTIER log CR-682`: clean rebase a94586b to 0a076aa, Inspector approved at 0a076aa,
`just check: pass` before the first push at a94586b (`work/just-check-a94586b1.log` ends `check: passed`, `exit 0`),
verified and CI green at 0a076aa. Changed tests: `verify.md` C1-C6. Requirements: C13. Repeated runs: C9, rows 1-7 and
the earlier fixes 20/20, row 8 5/5, row 11 19/20. The box names "unit, host and site tests of the table": rows 1-7;
rows 9, 10, 12 and 13 were not in that series, and the table gives their own run counts (Wording 1).

D6, gaps, decisions, project rules: PASS. The gaps of `verify.md` are in "Known gaps" (stall, unproven causes, 1 in 20,
runs before the dependency bumps, margin, no idle timing, older render). "Human decisions" matches `02-answers.md`; no
`issue:` line, so no ticket is owed. `pull-request.guidelines.md` and the template: conventional title, "No visual
change" with its reason, blast radius grade, "Autonomous decisions", "Internal references" last.

## Wording

Wording: Test plan: "20 of 20 for the unit, host and site tests of the table and the earlier fixes" -> "20 of 20 for the tests of the first seven rows of the table and of the earlier fixes"
Wording: Test plan: "the old tests of the reproduced causes fail and the new ones pass, as the table says" -> "the old tests of the first seven rows fail and the new ones pass, as the table says, at `0a076aa` (carried from `a94586b`: clean rebase onto dependency bumps)"
Wording: Test plan: "two SwRS updated, `just requirements-update`" -> "two SwRS updated, `just requirements-update`, verified at `0a076aa`"
Wording: Test plan: "Local gates at `0a076aa` (carried from `a94586b`)" -> "Local gates at `0a076aa` (carried from `a94586b`: clean rebase onto dependency bumps)"
Wording: Test plan: "for the autolink selection, at `0a076aa` (carried from `a94586b`)" -> "for the autolink selection, at `0a076aa` (carried from `a94586b`: clean rebase onto dependency bumps)"
Wording: Deliverables: "CFM examples shown in the Cream theme" -> "CFM (Collaborative Flavored Markdown, the project's specification) examples shown in the Cream theme"
Wording: Summary: "It follows the first list of such fixes and covers the other timing failures seen since." -> "It follows an earlier change that fixed a first set of such failures, and covers the others seen since."
