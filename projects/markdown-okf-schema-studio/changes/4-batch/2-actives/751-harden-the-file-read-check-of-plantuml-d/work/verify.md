# CR-751 verification: NOT VERIFIED

Head: 5b61255ae71bc29397805a563bcfe8bae9a73f23

Failed:
- C1 (every known case refused): round 4 lets through a read outside the workspace that `de0b0ca` refused.
- C9 (completion gate): `just check` passed, but CI fails `embed` and `security` on this CR's own files.

For the Chief of Staff: a private reproduction to move, and a temporary folder holding case texts to delete (both under "Left on the machine").

Delta pass after `de0b0ca`, Windows host. Linux and macOS not run. Base `9108e58b3`. Logs: `work/verifier/evidence/r4-*.log`.

## Claims

C1: FAIL, at 5b61255. Log: `evidence/r4-new-case.log`.
- Fail: one case, in neither private list. The head's check accepts it, and the head's renderer with the unmodified JAR reads a file outside the workspace. `de0b0ca` refuses it. `main` accepts it too, so it is not worse than `main`, but it is in what round 4 loosened. It is in scope: the owner's answer 1, every known case. Reproduction and cause: `<worktree>/out/cr751-verifier-finding/repro.cjs`.
- Specification's list (`node spec53-r4.cjs`, `evidence/r4-c1-c2.log`): as written or as a diagram, the head accepts only positions 4 and 27, both expected. 29, 49 and 53 are newly refused.
- Driver's list (`node c1c2.cjs`, same log): as at `de0b0ca`. Cases 1 to 29 refused as a diagram with 0 processes; 10 and 14 have inputs not refused from some included files; 30 is the known limit.
- For judgement, not counted: specification positions 46 to 48 are accepted from an included file, where the JAR reads nothing (syntax error, the inside control too). Position 43 is refused as written, but the renderer trims a diagram's first line, which makes it another text: a process starts and the JAR draws the line as text, reading nothing.

C2: pass, at 5b61255. Driver's list: counterparts of cases 1 to 23 and 25 to 29 accepted by head and `main`. Case 24's counterpart is accepted by `main` and refused by the head: newly refused, for the Chief of Staff to confirm. The counterparts of the three newly refused specification cases are tests of the diff and pass in the `just check` of C9.

C3: pass, at 5b61255. Log: `evidence/r4-c3-differential.log`. 2 seeds of 30,000 generated inputs: refused by `main` and accepted by the head, 0 and 0. A copy of the head without its first reading, same inputs: 1,914 and 1,989. A second weakened copy (restricted reads ignored) was not caught: the generated layout cannot show it. The run did not generate the C1 case above, which `main` accepts anyway.

C4: pass, at 5b61255. Log: `evidence/r4-c4-diagrams.log`.
- C4-PlantUML v2.11.0 copied into the workspace, which failed at `de0b0ca`: 16 of 16 samples, 7 of 7 library files and 42 of 42 theme checks accepted. With the library's local-include setting defined, the head accepts 16 of 16 (`de0b0ca` 0) and the JAR draws 14; the 2 others stop on a web address of the sample's own.
- `test/`, `docs/`, `examples/` of `main`: 430 checks, 420 accepted by `main`, 0 newly refused. 40 ordinary diagrams: 36 accepted by `main`, 0 newly refused. Bundled themes: 88, 0. C4 by URL or standard-library name: 32, 0.
- 5 more ordinary diagrams that build variable names, accepted by `main`: accepted by the head and drawn by the JAR.

C5: done, at 5b61255 for the specification's list. Official `plantuml-1.2026.8.jar`, sha256 equal to the release asset digest (`5e1ecfa8…2c462`), Temurin 21.0.13, started by the extension's renderer with the check stubbed out. Not patched.
- read outside: 1, 2, 5, 8, 9, 11 to 19, 21, 22, 39, 42, 44 to 48, 51.
- reads inside: 4 (inside marker shown, no outside marker), which settles it.
- not read: 3, 29, 43 (as the renderer sends it), 49, 52.
- not settled on this host, no pass: 6, 7, 10, 20, 23 to 28, 30 to 38, 40, 41, 50, 53.
- Driver's list, carried from de0b0ca (same JAR and inputs, the check is stubbed): read 1, 2, 3, 8, 10, 13 to 22, 24, 25; not read 9, 11, 12, 23, 26, 27; not settled 4, 5, 6, 7, 28, 29.

C6: pass, at 5b61255. Log: `evidence/r4-c6-timing.log`. 287 long lines, texts and included files, and 10 made for the built names of round 4: one over 1 s (20,000 includes of missing files, 1.6 to 2.3 s on the head, 1.8 to 2.1 s on `main`: there before this change); next is 557 ms. The bounds on depth, files, size and scans are carried from de0b0ca: round 4 does not touch the module that holds them.

C7: pass, at 5b61255. `git diff --numstat origin/main...HEAD -- test`: 2 files, both new, 841 insertions, 0 deletions. Round 4: 153 insertions, 0 deletions.

C8: pass, at 5b61255. `conflicts.md` now reads "(withheld)" where it held forms. The diff's documents and requirement, both commit messages, `work/pr-body.md` and the body of PR 913 use general words; the published tests are what question 2 allows, and none holds the C1 case.
- For judgement, not counted: `work/coder/r4.md` gives counts of the lists and says in general words where two inputs that stay accepted come from; `work/coder/r2.md` has a table by PlantUML class; the planning surface's history still holds the old lines of `conflicts.md` (the owner's call).

C9: FAIL, at 5b61255.
- `just check`: passed, not rerun. `work/gates/just-check-r4.log`, first line `check: format passed (1.3 s)`, last `check: passed`; `handoff CR-751`: `before first push at 5b61255ae: just check: pass`.
- CI, `gh pr view 913` at this head, run 52861699609:
  - `embed` FAILED: `src/core/render/plantUmlNamedReads.ts: eval( (1) is not in the eval allowlist`. Line 323 holds that text in a message string; `main` does not have it, `de0b0ca` does (its CI never ran).
  - `security` FAILED: plugin-scanner `DANGEROUS_DYNAMIC_EXECUTION` on that file and on `test/core/render/plantUmlFileReads.test.ts` and `plantUmlFileReadCases.ts`; `npm run package` fails too, with the gitleaks failures that follow from it.
  - `static` FAILED on `audit` only (`js-yaml`, GHSA-2xrw-5p2q-h55j). Not this CR's: it changes no dependency file.
  - `static-windows`, `static-windows-unit`, `visual-scope`, `viewer-graph`: passed. `static-unit`, `visual` (4) and `equality` (4): not finished when judged.

## Left on the machine

- The worktree is clean at `5b61255ae`; my probe folder `out/cr751-verifier/` is deleted; no background task runs.
- `<worktree>/out/cr751-verifier-finding/repro.cjs`: kept on purpose, ignored by git. It holds an unfixed case: move it beside the private lists before the worktree is removed. I may not write there.
- `%TEMP%/cr751-ver-zWTx4d`: NOT deleted, and it holds case texts of the private lists. Refusal: "refused: a shell write to C:/Users/gaeta/AppData/Local/Temp/cr751-ver-zWTx4d is outside the folders this agent may write in (...); the shell follows the same rule as Write and Edit". To be deleted by someone allowed to. I had written there by shell before the guard first refused it.
- `.private-cr751-probes/verifier/` (from the first pass: source extracts and the JAR, no case): still there.
- Other refusals, none worked around: the same guard refused a Write of a probe into that temporary folder; the removal safety check twice stopped a command of mine ("Dangerous rm operation on possibly-empty variable path"; "can't rule out a dangerous removal"), and I ran neither as it was.
