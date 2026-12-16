Head: 1a953f8e2b5880e0a7f54c0ea13e23d3474c6a36

Second look at the restacked branch, judged at 1a953f8 (PR 710 draft, base CR-612 branch). Earlier judgment at 97dae0b was NOT VERIFIED (requirements-lint only).

R1 (1a953f8). `git diff 97dae0b 1a953f8`: one file, requirements/tiers/log.md, one added blank line before `### CR-614 step 1: ...` (line 13). Nothing else. PASS.
R2 (1a953f8). `just requirements-lint` -> `requirements-log: passed`, exit 0 (was FAILED at 97dae0b). PASS.
C1 (1a953f8, re-run; tree differs from 97dae0b only by the log). `npx tsc -p .`: exit 0, no error. node --test of referenceChunks, incrementalRender, incrementalSanitize*, editEqualitySharding, perfComplexDocument: tests 114, pass 114, fail 0. PASS.
C2 (1a953f8, re-run). Bail-out on `{ref|numref|eq}` and `[x]: url` definitions injected in the compiled out/ copy of splitIntoRenderChunks: referenceChunks tests 7, pass 2, fail 5. Original compiled file restored: tests 7, pass 7, fail 0; `git status --short` empty. PASS.
C3 (1a953f8). `gh pr checks 710`: static 7m49 pass, static-windows 9m36 pass, security 3m41 pass, embed 2m28 pass, viewer-graph 2m34 pass, visual 6m1 pass, visual-2 11m19 pass, visual-3 10m19 pass, visual-4 13m35 pass (timeout 15 min), report/checks/visual-scope pass; heavy jobs (integration, acceptance, perf, stress, ...) skipping, as on any branch. Equality tests in visual parts 2-4 proved at the head. PASS.
Gates: before push at 1a953f8: just check: pass (log note). Log: `r7 approved at 97dae0b, committed as 1a953f8` backs the Review box.

UNVERIFIED: the perf campaign figures (not run this round, CoS decision); they stay in the PR's Known gaps.

PR body (as posted, read at 1a953f8): the diff of the CR is unchanged (R1), so Summary, Deliverables, Changes, Impacts, Known gaps still match. Only the SHA marks and measured figures are stale; the Driver updates them after this verdict:
Wording: Deliverables: "Measured at the pushed head: `visual` 5 min 39 s, `visual-2` 11 min 13 s, `visual-3` 12 min 14 s, `visual-4` 11 min 30 s" -> "Measured at `1a953f8`: `visual` 6 min 1 s, `visual-2` 11 min 19 s, `visual-3` 10 min 19 s, `visual-4` 13 min 35 s"
Wording: Test plan: "Local gates at `f9358a6`: `just check` passes" -> "Local gates at `1a953f8`: `just check` passes"
Wording: Test plan: "Review: approved at `f9358a6`" -> "Review: approved at `97dae0b`, committed as `1a953f8`"
Wording: Test plan: "Verified at `f9358a6`" -> "Verified at `1a953f8`"
Wording: Test plan: "CI green at `f9358a6`" -> "CI green at `1a953f8`"

VERIFIED
