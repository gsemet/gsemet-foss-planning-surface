# CR-751 verification: VERIFIED

Head: 403fc525b026818ca69683870bf8a91a72ad4a24

open: none

Delta pass after `1afa4b336` (round 6 and rebases), Windows host; Linux and macOS not run here. Base `e82ba90`. Logs: `work/verifier/evidence/r6-*.log`, names only. No image in this pass.

## Claims

C1: pass, carried from 1afa4b3: the move's only product change is three pattern lines that match the same lines. Judged at 403fc525b, log `evidence/r6-c1-c2.log`:
- `range-diff dc84f3805..1afa4b336 e82ba90..c61606aa5`: the first three commits identical, one new commit. `c61606aa5` and `403fc525b` have the same tree (`ca62a64b`).
- The new commit changes one pattern line each: `FUNCTION_LINE`, `STYLE_IMPORT`, the `themeFolder` one.
- Old against new, 5.8, 13.0 and 19.2 million short strings, and 33 million built from longer fragments for the first: same match, captures or replacement, 0 differences.

C2: pass, carried from 1afa4b3: same proof as C1. The one diagram `main` added in the rebase is accepted.

C3: pass, carried from 1afa4b3: the three patterns match the same lines.

C4: pass, carried from 1afa4b3: same reason. `main`'s only new PlantUML diagram (an ordinary class diagram, in its tests) is accepted at 403fc525b.

C5: carried from 5b61255: neither the private lists nor the JAR changed, and the check is stubbed out for this claim. Positions as recorded then:
- Specification's list: read outside 1, 2, 5, 8, 9, 11 to 19, 21, 22, 39, 42, 44 to 48, 51; reads inside 4; not read 3, 29, 43 (as the renderer sends it), 49, 52; not settled 6, 7, 10, 20, 23 to 28, 30 to 38, 40, 41, 50, 53.
- Driver's list: read 1, 2, 3, 8, 10, 13 to 22, 24, 25; not read 9, 11, 12, 23, 26, 27; not settled 4, 5, 6, 7, 28, 29.

C6: pass, at 403fc525b. Log: `evidence/r6-c6-timing.log`. Processor load 91 to 97 %.
- The line that failed last pass (90 s at 300,000 characters): 57 ms. The three patterns, worst line of each: under 200 ms at 1,000,000 characters (a diagram may hold 1 MiB); `main` takes 27 s at 100,000 characters on the third.
- Other quadratic line patterns: none found. 147 patterns of the check (103 not on `main`) timed on generated long lines, none grows faster than its line; the search finds the three old ones. The whole check on 135,812 lines of 8,000 characters and 33,820 of 24,000: none grows with the square. A search, not a proof.
- The CR's time test would fail on the previous code: its inputs 66, 67 and 68 take 10 to 28 s at `1afa4b336`, 8 ms or less at the head.
- Existing bounds: unchanged by the move.
- For judgement, not counted: a 5,000,000 character included line of the first shape takes 1.0 to 1.5 s and is refused by an existing bound. Input 19 of the time test (not from this round) takes 0.3 to 0.6 s of processor time, but up to 13 s of wall time on this loaded machine (file system calls); the test limits processor time, so it is not affected.

C7: pass, at 403fc525b. `git diff --numstat e82ba90 HEAD -- test`: 3 files, all new in the CR, 0 deletions. Round 6 keeps the 1,000 ms limit and the earlier inputs, moves the timing to a worker and asserts that it finished.

C8: pass, at 403fc525b. The new commit message, the CHANGELOG line, the requirement log rows, the PlantUML page, `work/pr-body.md`, the body of PR 913 and `work/coder/r6.md` use general words and pattern names; no file-read case form is added. The test adds three long-line timing inputs, what question 2 allows.

C9: pass, at 403fc525b.
- `just check`: passed, not rerun. `work/gates/just-check-r6b.log`, `check: passed`; `handoff CR-751`: `before first push at c61606aa5: just check: pass`; same tree as the head.
- CI, `gh pr view 913` at this head, merge state CLEAN: every check that ran succeeded, `static`, `static-unit`, `static-windows-unit`, `security` and `embed` included; none unfinished. Not run (skipped on a pull request): `integration`, `acceptance`, `stress`, `perf`, `gallery`, `release-check`, `toc-loop`, release jobs.

## Left on the machine

- The worktree is clean at `403fc525b`; my probe folder (`.private-cr751-probes/verifier-r6/`) and my temporary fixture folder are deleted; no background task of mine runs.
- From earlier passes, not touched: `work/scratch/verifier/`, `.private-cr751-probes/verifier/`, `verifier-r4/` and `verifier-r5.md`.
