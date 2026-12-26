# CR-702 verification: VERIFIED (restack, delta pass)

Head: b9cc98964e63221845a597b643d0ff9523f79823

C1 to C7 hold.

open: none

## Conditions

PR #824 head and `git ls-remote origin`: b9cc9896 on `main` 17f10de5, its parent. Worktree clean before and after.
Interdiff: `git range-diff 98d52a9f..c0fa161b 17f10de5..b9cc9896`: one commit, the CR's `-`/`+` lines unchanged, context only (the CHANGELOG conflict, `work/conflict-resolver/conflicts.md`). The base also changed `highlight.ts` (highlight cache) and GFM-007 (cache note, file lists), outside the CR's lines.
Run by me: `just requirements-update` and read-only `git` and `gh` commands. No test, no gate, no new measurement. No image: text-only change.
Previous pass: `work/verifier/verify-c0fa161b.md`. "CR-684" is its folder under `changes/4-batch/3-done/`.

## C1

C1 holds, judged at b9cc9896. `git diff --numstat origin/main...HEAD`: `CHANGELOG.md` 1+ 1-, `requirements/tiers/log.md` 1+ 1-, `SwRS-MDOKFSTUDIO-GFM-007.md` 1+ 0-, `src/core/render/highlight.ts` 2+ 1-.
The `+`/`-` lines of that diff and of `git show e07a25de` have the same sha1, d3959a3b51e168e071e4b714ad68b5d9961628fa. No line of `main` is lost in the resolved CHANGELOG (1+ 1-).

## C2

C2 holds, judged at b9cc9896. `git diff origin/main...HEAD -- src/core/render/highlight.ts`: one hunk, ` * machine.` becomes the two comment lines ending `as with the` / `published grammar.`, inside the comment of `MAX_COLOURED_LINE_LENGTH`.

## C3

C3 holds, judged at b9cc9896. `git grep -n -i -E "second and a half|the known issue on C# is removed" HEAD -- CHANGELOG.md requirements src`: no output, exit 1.

## C4

C4 holds, judged at b9cc9896. `git grep` of `4.1 to 7.2 s|non-Latin`: `CHANGELOG.md:10`, `log.md:65`, `SwRS-MDOKFSTUDIO-GFM-007.md:178`, `highlight.ts:80`, all naming the same limit and figure (the `non-Latin` hit in EDIT-088 is about keyboard shortcuts).
The source of the figure, CR-684 `work/verify.md`, "C2": carried from c0fa161: the CR's texts did not change.

## C5

C5 holds, judged at b9cc9896. `just requirements-update`: exit 0, `0 indexes updated`, `0 requirement OKF projections updated`, `git status --short` empty afterwards; no warning names GFM-007 (`work/verifier/requirements-update-b9cc989.log`).
`requirements-lint`: CI job `static` of run 51944081586 at b9cc9896: `check: requirements-lint passed (95.4 s)`.

## C6

C6 holds, carried from c0fa161: the CR's lines are unchanged, and the claim was met before the first push (`work/gates/just-check-c0fa161b.log`, first line c0fa161bb07e75a39cdef831813ba94ba8df42ca, `unit`, `release-tests`, `requirements-lint` passed, `EXIT 0`; `chantier log CR-702`: note at 08:22:26Z, push at 08:22:34Z).
`just check` was NOT run at b9cc9896 before the restack push (`conflicts.md`: "on the launch order"). At b9cc9896 the proof is CI, see C7; the constitution, section 4, accepts it for completion.

## C7

C7 holds, judged at b9cc9896. `gh pr checks 824` (exit 0) after `--watch`: `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `viewer-graph`, `visual-scope`, `visual` 1 to 4, `equality` 1 to 4, `report`, `checks` pass.
Skipped, not counted as green: `acceptance`, `integration`, `perf`, `stress`, `toc-loop`, `release-check`, `gallery`, `pages`, `release`, `tag-release` (none asked by C7 for this change).
`gh run view 51944081586`: headSha b9cc98964e63221845a597b643d0ff9523f79823, conclusion success.

## PR description

Not judged in this pass (not given). The earlier finding (decision missing from the body) was closed at c0fa161 (`work/verify-description.md`). The body still names c0fa161 in four Test plan lines (`ship` warning in `chantier log CR-702`, 11:55:53Z): its check at b9cc9896 is still owed.
