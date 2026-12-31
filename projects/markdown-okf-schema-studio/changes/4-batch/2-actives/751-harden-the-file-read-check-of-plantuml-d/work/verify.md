# CR-751 verification: NOT VERIFIED

Head: 1afa4b3368286fe65be7f7bfafb23b14f69624b5

Failed:
- C6 (long hostile lines in under a second): a pattern new in round 5 takes time with the square of the line length (90 s on one 300,000 character line; `main` 0 ms).

Delta pass after `5b61255ae`, Windows host; Linux and macOS not run here. Base `dc84f3805`. Logs: `work/verifier/evidence/r5-*.log`.

## Claims

C1: pass, at 1afa4b336. Log: `evidence/r5-c1-c2.log`.
- The read round 4 had reopened (private reproduction): refused in every form, no process started; `main` accepts it.
- Specification's list: as written or as a diagram the head accepts only 4 and 27, both expected. Driver's list, "still refused": 14 positions, none accepted. `main` accepts all 53 of the specification's list.

C2: pass, at 1afa4b336. Same log.
- Case 24: its 21 refused inputs refused, its 4 accepted inputs accepted and read inside only with the unmodified JAR.
- Newly refused harmless input, by position: further case 26, precaution 1.
- What round 5 newly accepts: hand-written programs and 3,000 generated ones run with the unmodified JAR, none read outside.
- For judgement, not counted: an input only the first reading refuses is accepted when its file is reached through a path that calls a constant function (`main` accepts it too). Found so: unterminated comment blocks and position 2 of "still refused"; the JAR reads nothing outside for them.

C3: pass, at 1afa4b336. Log: `evidence/r5-c3-differential.log`. 2 seeds of 30,000 generated inputs: refused by `main` and accepted by the head, 0 and 0. A copy without the first reading: 31 of 5,000 found.

C4: pass, at 1afa4b336. Log: `evidence/r5-c4-diagrams.log`. C4 library copy kept in the workspace: 16 samples, 7 library files, 21 themes accepted; the JAR draws all but 2 samples, which ask for a web address. Repository diagrams (212 checks) and 26 ordinary diagrams: none that `main` accepts is newly refused.

C5: carried from 5b61255: round 5 changes neither the private lists nor the JAR, and the check is stubbed out for this claim. Read, not read and not settled positions, as recorded then:
- Specification's list: read outside 1, 2, 5, 8, 9, 11 to 19, 21, 22, 39, 42, 44 to 48, 51; reads inside 4; not read 3, 29, 43 (as the renderer sends it), 49, 52; not settled 6, 7, 10, 20, 23 to 28, 30 to 38, 40, 41, 50, 53.
- Driver's list: read 1, 2, 3, 8, 10, 13 to 22, 24, 25; not read 9, 11, 12, 23, 26, 27; not settled 4, 5, 6, 7, 28, 29.

C6: FAIL, at 1afa4b336. Log: `evidence/r5-c6-timing.log`.
- `FUNCTION_LINE` in `src/core/render/plantUmlConstantFunctions.ts` (new in round 5) backtracks on a long run of blanks: two neighbouring blank repetitions around an optional part.
- One hostile line (shape in the Verifier's reply): 1.4 s at 40,000 characters, 6.2 s at 80,000, 90 s at 300,000; `5b61255ae` and `main`: 6 ms or less. The same from an included file.
- The line is accepted and the process starts after the wait. A diagram may hold 1 MiB and an included file 5 MiB, so no existing bound stops it.
- The CR's hostile-text time test has no such line, which is why `just check` and CI pass.

C7: pass, at 1afa4b336. `git diff --numstat dc84f3805...HEAD -- test`: 2 files, both new, 0 deletions.

C8: pass, at 1afa4b336. The three commit messages, the diff's requirement and log rows, `work/pr-body.md` and the body of PR 913 use general words; the published tests are what question 2 allows.
- For judgement, not counted: `work/coder/r5.md` gives counts and positions of case inputs, as r4.md did.

C9: pass, at 1afa4b336.
- `just check`: passed, not rerun. `work/gates/just-check-r5.log`, last line `check: passed`; `handoff CR-751`: `before first push at 1afa4b336: just check: pass`.
- CI, `gh pr view 913` at this head: every check that ran succeeded, `static`, `embed` and `security` included. Not run (skipped on a pull request): `integration`, `acceptance`, `stress`, `perf`, `gallery`, `release-check`, `toc-loop`, release jobs.

## Left on the machine

- The worktree is clean at `1afa4b336`; my probe folders under `out/` are deleted; no background task of mine runs.
- `work/scratch/verifier/`: scripts of earlier passes, ignored by git, not touched in this pass.
- `.private-cr751-probes/verifier/` (from the first pass: source extracts and the JAR, no case): still there.
