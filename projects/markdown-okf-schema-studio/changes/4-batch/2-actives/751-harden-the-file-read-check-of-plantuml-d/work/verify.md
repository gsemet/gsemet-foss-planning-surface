# CR-751 verification: NOT VERIFIED

Head: de0b0ca43d8680eb1ad420370ebab12940acd9a3

Failed:
- C4 (ordinary diagrams): a vendored copy of C4-PlantUML that `main` draws is refused.
- C8 (names only): `work/conflict-resolver/conflicts.md` holds forms, pushed to the public planning surface.

UNVERIFIED:
- C9 (completion gate): `just check` passed; CI is queued on the forge, not run.

Full pass, Windows host. Linux and macOS not run. Base `9108e58b3`. Every claim is judged at `de0b0ca`.
Scripts hold no case: `work/scratch/verifier/`. Logs: `work/verifier/evidence/`.

## Claims

C1: pass, at de0b0ca. `node c1c2.cjs` (my own transcription of the private list, base and head bundled apart): cases 1 to 29 refused by the head as a diagram, the renderer returns an error and starts 0 processes; `main` accepts each as a diagram (case 23 is already refused by `main` with restricted reads only). Cases 1 to 9, 11 to 13 and 15 to 29 are also refused from both kinds of included file. Cases 10 and 14 have inputs that are not refused from some included files; the JAR reads nothing through those. Log: `evidence/c1-c2.log`.

C2: pass, at de0b0ca. Same run: the counterparts of cases 1 to 23 and 25 to 29 are accepted by head and `main`. Case 24's counterpart is accepted by `main` and refused by the head: newly refused, for the Chief of Staff to confirm.

C3: pass, at de0b0ca. 2 seeds of 30,000 generated inputs: refused by `main` and accepted by the head, 0 and 0. Two deliberately weakened copies of the head, same inputs: 185 and 1,906. Log: `evidence/c3-differential.log`.

C4: FAIL, at de0b0ca. Log: `evidence/c4-diagrams.log`.
- Pass: the diagrams of `test/`, `docs/` and `examples/` (430 checks, 420 accepted by `main`, 0 newly refused), 40 ordinary diagrams written for this run (36 accepted by `main`, 0 newly refused), the bundled themes (88, 0), and C4-PlantUML through its URL or standard-library names (32, 0).
- Fail: C4-PlantUML v2.11.0 copied into the workspace. `main` accepts, the head refuses: 16 of 16 samples over the local copy, 6 of 7 library files, 21 of 42 theme checks. Message: the library's own literal URL include "is computed and cannot be checked".
- Reproduced with the library's local-include setting pointed at the workspace and its container file included: the unmodified JAR without the check draws it (persons, relations, legend), reading inside only; `main` accepts; the head refuses.
- Cause, by bisection: `C4.puml` line 270 and the other statements of its kind. After one of them, every later include is judged computed, a literal local path, URL or standard-library name included, also when the statement sits in a procedure never called (`src/core/render/plantUmlNamedReads.ts`). Line 270 gives the built name a literal first character, so it looks followable.
- This also contradicts the new S2 row of SwRS-MDOKFSTUDIO-DIAG-048 that says ordinary diagrams with procedures, variables and loops that read nothing outside are rendered.

C5: done, at de0b0ca. Official `plantuml-1.2026.8.jar`, sha256 equal to the GitHub release asset digest (`5e1ecfa8…2c462`), Temurin 21.0.13, started by the extension's renderer with the check stubbed out, marker files outside the workspace, positive controls inside seen for each reader. Not patched.
- read: 1, 2, 3, 8, 10, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 24, 25 (at least one input of the case; for 14 not every input).
- not read: 9, 11, 12, 23, 26, 27 (PlantUML's own folder restriction, as the extension sets it, stopped the read).
- not settled on this host, no pass: 4, 5, 6, 7, 28, 29.
- Every one of them is refused by the head (C1).

C6: pass, at de0b0ca. 287 long lines, texts and included files: one over 1 s (20,000 includes of missing files, head 1,538 ms, `main` 1,781 ms: there before this change and not slower); next is 509 ms. Depth 9, 65 files, a file over 5 MiB and 17 image starts are still refused; depth 7 and 64 files still accepted. Log: `evidence/c6-timing.log`.

C7: pass, at de0b0ca. `git diff --stat 9108e58b3..de0b0ca43 -- test`: 2 files, both new, 688 insertions, 0 deletions, so no existing assertion changed. They pass in the `just check` cited under C9.

C8: FAIL, at de0b0ca.
- Pass: the diff's documents and requirements, the commit message, the branch name, `work/pr-body.md` and the body of PR 913 use general words. The published tests are what question 2 allows.
- Fail: `work/conflict-resolver/conflicts.md`, lines 14 and 19, hold literal forms (the family of cases 4 and 6). Committed and pushed on the planning surface's `origin/main` (`93975c580`, `659ab3172`). The specification allows names and positions only there. Rewriting the lines leaves the history; what to do with it is the Chief of Staff's or the user's call.
- For their judgement, not counted: `work/coder/r2.md` has a table of where the further cases come from, by PlantUML class, with their numbers; no input or form.

C9: UNVERIFIED in part, at de0b0ca.
- `just check`: passed, not rerun. `work/gates/conflict-resolver-just-check-de0b0ca43.txt`, first line `check: format passed (0.4 s)`, then `check: passed`, `wait-end exit=0`; `handoff CR-751`: `before first push at de0b0ca43: just check: pass`.
- CI: not run. `gh pr view 913` at head `de0b0ca43`: static, static-unit, static-windows, static-windows-unit, security, visual-scope, viewer-graph and embed QUEUED; the others SKIPPED.

## Left on the machine

- The worktree is clean at `de0b0ca43`; my probe folder `out/cr751-verifier/` is deleted; no background task runs.
- `.private-cr751-probes/verifier/` (source extracts and the JAR, no case): created by a shell command before the write guard refused that folder; not written since.
- `%TEMP%/cr751-ver-kiDsz1` (source extracts, JAR, bundles, no case): the guard refused both a later write and its deletion, "outside the folders this agent may write in"; left in place for someone allowed to delete it.
