Head: ea868515f13bc1c0d4d6fbdd7b2e0a395f0ded04

Third look, judged at ea86851 (PR 710, draft, base main; branch rebased onto origin/main b11efcd6 after CR-612 merged). Earlier judgment: VERIFIED at 1a953f8 (previous text: R1 log blank line fix, C1 tests, C2 bail-out mutation, C3 CI).

R1 (ea86851). `git diff --stat 1a953f8 HEAD`: empty output, so the tree is identical to the one verified at 1a953f8. `git merge-base HEAD origin/main` = b11efcd6 = origin/main tip: branch sits on current main. `git diff --stat origin/main HEAD`: 25 files, 1483 insertions, 68 deletions, all CR-614 files (incrementalRender.ts, mystRenderer.ts, corpus and equality tests, perf probes, log, SwRS-LIFE-069, CONTRIBUTING, justfile, package.json, scope paths). `git status --short` empty. PASS.
R2 (ea86851). `just requirements-lint`: `1337 requirements, 0 errors, 41 warnings`, `requirements-log: passed`, use case diagrams parse. PASS.
C1 (ea86851, re-run after `npm ci` to refresh stale node_modules). `npx tsc -p .`: exit 0. `node scripts/node-test.mjs unit` of incrementalSanitize*, referenceChunks, incrementalRender, editEqualitySharding, perfComplexDocument: tests 114, pass 114, fail 0. PASS.
C2 (carried from 1a953f8: tree identical, R1; bail-out mutation of referenceChunks not re-run). referenceChunks alone at ea86851: tests 7, pass 7, fail 0.
C3 (ea86851). `gh pr checks 710`: checks, embed 2m17, report, security 2m45, static 5m53, static-windows 7m54, viewer-graph 2m36, visual 5m44, visual-2 11m41, visual-3 10m3, visual-4 13m36, visual-scope: all pass. acceptance, integration, perf, stress, gallery, pages, release, release-check, tag-release, toc-loop: skipping. PASS for the ones run.
Gates: before push at 1a953f8: just check: pass (log note, carried: identical tree). Review box backed by log `r7 approved at 97dae0b, committed as 1a953f8`.

UNVERIFIED: heavy CI jobs (integration, acceptance, perf, stress) did not run at this head; the perf campaign figures (not run, CoS decision; stay in the PR's Known gaps).

PR body (as posted, read at ea86851): description matches the diff (R1). Only SHA marks and CI times are stale; the Driver updates them:
Wording: Deliverables: "Measured at `1a953f8`: `visual` 6 min 1 s, `visual-2` 11 min 19 s, `visual-3` 10 min 19 s, `visual-4` 13 min 35 s" -> "Measured at `ea86851`: `visual` 5 min 44 s, `visual-2` 11 min 41 s, `visual-3` 10 min 3 s, `visual-4` 13 min 36 s"
Wording: Test plan: "Local gates at `1a953f8`: `just check` passes" -> "Local gates at `1a953f8` (same tree as `ea86851`): `just check` passes"
Wording: Test plan: "Verified at `1a953f8`" -> "Verified at `ea86851`"
Wording: Test plan: "CI green at `1a953f8`" -> "CI green at `ea86851` (heavy jobs skipped)"

VERIFIED
