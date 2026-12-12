# Verify CR-607 (PR 699), round 4

Head: 29a10d1bb7d6570a948d540115ab38ca29dc4480

Judged at 29a10d1 (worktree `batch-14-CR-607`, clean status). Logs in `verifier/evidence/` (`r4-*`). Round 3 judgment (fc42656) is superseded for the description; code claims below are re-run at head.

## Claims proved

1. Targeted tests, 29a10d1: `npx tsc -p .` (no error) then `node scripts/node-test.mjs unit out/test/session/frontmatterOnce.test.js out/test/session/dependencyWatch.test.js out/test/session/editLockReadyRace.test.js out/test/core/state/editLock.test.js out/test/session/restrictedSettings.test.js`: exit 0, `tests 59, pass 59, fail 0` (`r4-head-targeted.log`), including "the analysis key differs when a link root or where it comes from differs".
2. The new keyOf test fails without the change, 29a10d1: with `src/session/features/frontmatter.ts` replaced by `git show HEAD~1:...` (only the two `preview.rootSources.*` key lines removed, `git diff --stat`: 2 deletions), `npx tsc -p .` then `node scripts/node-test.mjs unit out/test/session/frontmatterOnce.test.js`: exit 1, `tests 9, pass 8, fail 1`, the failing test is that one (`r4-keyof-reverted.log`). File restored with `git checkout --`, `git status --short` empty, rebuilt.
3. CI, 29a10d1: `gh pr checks 699` (`r4-pr-checks.log`): static, static-windows, security, visual, visual-2, visual-3, visual-4, embed, viewer-graph, report, visual-scope, checks all pass; integration, acceptance, perf, stress skipping; none fail. `gh pr view 699`: headRefOid 29a10d1bb7d6570a948d540115ab38ca29dc4480, draft true, base main. Heavy run 49021501799 green at 55b0cad (before the rebase) is not a proof at this head; the body says so.
4. Full unit suite, 29a10d1: `node scripts/node-test.mjs unit "out/test/{build,core,host,host-memory,host-vscode,host-web,node-services,page,session,site}/**/*.test.js"`: exit 0, `tests 6845, pass 6828, fail 0, skipped 17` (`r4-unit-full.log`).
5. Requirements, 29a10d1: `just requirements-lint` exit 0 (`r4-reqlint.log`); `requirements/tiers/log.md` has the CR-607 entry (line 24).
6. Table of the body at head: `frontmatterOnce` (analyses 1 per edit, 0 resolutions after a body edit, 1 after a link-bearing edit) and `dependencyWatch` (only `*` patterns, none `**`, no watcher with `watch: false`, an unrelated file dropped before `invalidate` and `realpath`) pass at head (claim 1); `grep '\*\*/\*' src/session/dependencyWatch.ts src/session/sessionFactory.ts`: no match. Base-side failures carried from fc42656 (`verifier/evidence/base-500e902-new-tests.log`): same test files, code of those features unchanged by round 4 (round 4 touched only frontmatter.ts key, two tests, log).
7. Long gate: none in the project's rules; the Driver's ship line says `no long gate passed`; not run by me.
8. Review: Driver's log `r4 inspector approved at b3a0ed6...`, `r4 approved at b3a0ed6, committed as 29a10d1b`.

## Claims failed

A. The description as posted on the forge is stale at the pushed head (`r4-body-posted.md`, diffed against `work/pr-body.md`): the posted Details lacks the bullet for the round 4 change in `src/session/features/frontmatter.ts` (key carries the roots and their sources, a delivered change unmentioned), and its checklist still names `55b0cad` and `fc42656` (`Local gates at 55b0cad`, `Evidence ... after at fc42656`, `Review: approved at 55b0cad`, `Verified at fc42656`, `CI green at fc42656`), so the head moved past those proofs. The updated `work/pr-body.md` is not posted. The Driver's ship line already listed these five lines as off.

## Wording

- Details, Test plan: "- [ ] Evidence: before at `500e902`, after at `29a10d1`: the new session tests fail on the base and pass at the head" -> "- [x] Evidence: before at `500e902`, after at `fc42656` (carried) and `29a10d1`: ..." (proof is recorded in this file; check it once the body is posted)
- Details, Test plan: "- [ ] Verified at `29a10d1`" -> leave unchecked until a VERIFIED pass at the posted body.

NOT VERIFIED

## Description pass 2 at 29a10d1 (posted body, `gh pr view 699 --json body`)

Head: 29a10d1bb7d6570a948d540115ab38ca29dc4480 (worktree HEAD equals headRefOid, status clean).

Local gates box: `chantier log CR-607` holds `before first push at 29a10d1: just check: pass (coder r4 run on the same uncommitted tree, committed unchanged; work/coder/r4.md)`; `work/coder/r4.md` Gates: `just check`: pass (all 17 steps). `git show --stat HEAD` and `git diff b3a0ed6 HEAD --stat` list the same 4 files (log.md, frontmatter.ts, frontmatterOnce.test.ts, restrictedSettings.test.ts), the files the coder's r4.md names: committed tree equals the reviewed diff. Box proved. Other boxes proved (claims 3, 6, 8; changelog and requirements in claims 5). Only "Verified at 29a10d1" is unchecked, on purpose. Body renders, no stale SHA, no gap left out.

Wording: none.

VERIFIED
