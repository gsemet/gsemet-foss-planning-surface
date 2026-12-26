# CR-684 verification: NOT VERIFIED

Head: f97fa21073a9b51dcf84a239fb601c6edb5f265e

Failed:
- C2 (see "C2"): a 3,000-character line, one piece repeated, takes 4.1 to 7 s alone; the limit is 3 s.
- CHANGELOG figure (see "Claims"): "under a second and a half on its own" does not hold.

All else holds: the hostile lines, the colours, the tests (C1, C3 to C9).
The slow line costs the same with the published grammar: it is not a regression.
UNVERIFIED: CHANGELOG "several long runs of spaces took a minute or more" (see "Claims").

## Conditions

All at f97fa21. Windows 11, 16 logical processors, shared machine at 70 to 100 % load; never more than 2 processes of mine.
Logs: `verifier/evidence/` (home paths redacted). Scripts: `scratch/verifier/`.
Build: `node esbuild.mjs` at the head; `out/src` and `out/test` compiled 06:36 by the Driver's `just check`, after the commit (06:35).
"Published" below is a copy of that build whose `highlight.js` imports `@shikijs/langs/csharp` 4.8.1 (copies removed after use).

## Real flow

`node scratch/verifier/flow.cjs <worktree>`: `renderMyst` of the built renderer, one `csharp` fence per line, then all in one document.
Every block is coloured and keeps its text. 140 characters: 2 to 13 ms; 3,000: 3 to 32 ms; nested tuple at 240 and 3,000: 3 and 9 ms; `0b1_…z`: 6 ms; `delegate` runs: 26 ms; U+200B name and run: 105 ms; C# fence in a `markdown` fence: 4 ms, coloured as C#; 17 fences: 506 ms.

## C1

C1 holds. `node --test --test-concurrency=1 out/test/core/render/csharpGrammar.test.js out/test/core/render/highlight.test.js`: 36 pass, 0 fail (`tests-head.log`).
Run by me although tests are the Driver's: the CR adds this test file.
Same test file against the published grammar (`c1-published.log`, `c1-published-2.log`), 4 of 4 run tests fail: `f(var .` 140 characters 123,285 ms; `class … {` and spaces (1,500) 10,291 ms; `f(int[` 15,970 ms; U+200B line 14,081 ms. Limit 5,000 ms.
The other timed tests were not run on the published grammar; `(.end`, `[] ` and `f(int[` are covered by the timings of C2.

## C2

C2 fails on its sweep limit. The four trial lines hold.

Trial lines, `node scratch/verifier/trial.cjs <highlight.js> <lengths>`, one process each, published stopped at 120 s (`before-published.log`, `after-head.log`):

| Line | published 100 | published 140 | head 100 | head 140 | head 3,000 |
| --- | --- | --- | --- | --- | --- |
| `f(` `var .` | 1.7 s | over 120 s | 4 ms | 4 ms | 53 ms |
| `(` `.end ` | 1.9 s | over 120 s | 4 ms | 4 ms | 55 ms |
| `class A : B { public ` `[] ` | over 120 s | over 120 s | 20 ms | 19 ms | 37 ms |
| `f(int[` `, ` | over 120 s | over 120 s | 39 ms | 4 ms | 13 ms |

Own sweep of repeated pieces (`sweep.cjs`, 56,131 lines, `sweep-11.log`): none over 10 s; slowest 3.6 s under load, 2.0 to 2.2 s timed alone (`alone-11.log`): long CJK names.
Sweep of long Cyrillic names in statement shapes (`names.cjs ж`, 174 of its 560 lines run, `names.log`), then alone, 5 runs each (`names-alone.log`):

| 3,000 characters | head | published |
| --- | --- | --- |
| `struct S { catch (` + `ж` repeated | 5.6 to 7.2 s | 5.5 to 7.1 s |
| `struct S { operator ` + `ж` repeated | 3.2 to 4.9 s | 3.1 to 4.7 s |
| the same two with `a` | 0.39 to 0.56 s | 0.47 to 0.69 s |

Again through `renderMyst` at 74 to 76 % load (`confirm.log`): `struct S { catch (` + `ж`: 750 characters 0.29 s, 1,500 1.26 s, 3,000 4.8, 4.1, 4.1 s; with `a` 0.56 to 0.63 s.
Reproduce: a `csharp` fence holding `"struct S { catch (" + "ж".repeat(2982)`.
The recorded sweeps used Latin names; their note names this shape ("long identifier, the `catch` pattern", 714 ms).
The cost is the grammar's on non-Latin letters, the same before and after: no loop that doubles.

## C3

C3 holds. `node scratch/verifier/compare.cjs <head> <published> <seed> <wraps> <lines> [hover]`: markup of `highlightCodeBlocks`, so both themes.
Own 78-line ordinary sample (`sample.cs.txt`) and 5,100 re-wrapped forms of it (newlines, tabs, comments, spaces around marks, slices), seeds 41, 97, 5: 0 differences (`compare-41.log`, `compare-97.log`, `compare-hover.log`). The unit test's sample passes (C1 run).

## C4

C4 holds. Own random short lines: 310,000 plain and 60,000 in a U+200B block, 0 differences (same logs).
Recorded run checked: `scratch/r4/compare.sh` compares content, both colours and font style; its 37 logs all say 0 differences, and their counts add up to 1,380,000 plain and 450,000 U+200B lines. The fixed-seed unit test passes.

## C5

C5 holds. `node scratch/verifier/c5.cjs <copy of the build>`: test "the rewrite leaves no ambiguous part" passes unchanged, and fails for each of 40 replacements removed in turn (`c5-removals.log`).

## C6

C6 holds. Both "in a fence inside a Markdown block" tests pass (C1 run), and the real flow above.

## C7

C7 holds. `git diff --stat c1884361 HEAD -- test/core/render/highlight.test.ts` is empty; its tests, S10 and S11 included, pass (C1 run).

## C8

C8 holds. The diff removes "C# apart" and the "Known limit" from `highlight.ts` and the Known issue from GFM-007, which gains S13; a repository search finds no other text saying C# is unbounded.
`just requirements-lint` not rerun (Driver's check): `requirements-lint passed (303.7 s)` in `gates/just-check-f97fa210.log`.
Related to C2: the `highlight.ts` comment now says the slowest shapes found take about 3 s; the C# line of C2 takes 4.1 s or more here.

## C9

C9 holds. `gates/just-check-f97fa210.log`: first line f97fa21073a9b51dcf84a239fb601c6edb5f265e, `check: passed`, `exit 0`.
`gh pr checks 819`: every run job passes, real-window and release jobs skipped; `gh pr view`: head f97fa21, draft, base main.

## Claims

- CHANGELOG, "the slowest line found at 3,000 characters … takes under a second and a half on its own": does not hold.
  Alone: the two Cyrillic lines of C2 take 3.2 to 7.2 s; a long CJK, Cyrillic or Hangul name in `class C { ` at least 1.8 s (`letters.log`, `letters-2.log`); the known U+200B `(a, b).` line at least 1.53 s, median 1.7 to 1.9 s (`repeat.log`, `repeat-2.log`).
  Measured on a loaded machine; no idle one was available.
- CHANGELOG, "colours are unchanged": holds (C3, C4).
- CHANGELOG, "a minute or more": `f(var .` holds (123 s); nested and binary lines rest on `scratch/r4/nested-old.log` (95 s) and `binary-old.log` (163 s), not rerun.
  Runs of spaces: not re-measured; the round 4 note measured it on 4.6.1 only.
- PR body, Summary, "slowest line found … under two seconds": does not hold (same lines). "found none over 1.5 s" is true of its own sweeps only.
- PR body, counts of compared lines, 37 patterns (unit test), 615 patterns and 32 with a loop, 11 of degree two (`scratch/r4/eda-*.log`, `degree-final.log`, read, not rerun): consistent.
- PR body, times of the trial table: agree with C2 within the load.

## Ways out

- Make the C# line of C2 take under 3 s; or the owner accepts long non-Latin names as outside C2.
- In the latter case, correct the CHANGELOG figure, the PR body's "under two seconds" and Known gaps, and the `highlight.ts` comment.
