# Verify CR-607 (PR 699)

Head: fc426560f369ee81ddaa358cd1801cb4f1197c48

Judged at fc42656 (worktree `batch-14-CR-607`, `git rev-parse HEAD` = the line above, clean status). Base `origin/main` = 500e902d,
equal to the merge-base (`git merge-base HEAD origin/main` = 500e902dbcddfe1d9182707944422c5009feb792): the branch is rebased.
Logs are in `verifier/evidence/` (the user's name in a temp path is replaced by `<user>`).

## Claims proved

1. Evidence 1 (PERF-14), fc42656: `npx tsc -p .` then
   `node scripts/node-test.mjs unit out/test/session/frontmatterOnce.test.js out/test/session/dependencyWatch.test.js out/test/session/editLockReadyRace.test.js out/test/core/state/editLock.test.js`
   in the worktree: `tests 39, pass 39, fail 0` (the 8 `frontmatterOnce` tests included).
   On the base 500e902 (detached worktree, only `test/session/frontmatterOnce.test.ts`, `dependencyWatch.test.ts`, `editLockReadyRace.test.ts`,
   `watchFixture.ts`, `analysingFrontmatter.ts` copied in, `npx tsc -p .`, same command without `editLock.test.ts`):
   `tests 21, pass 3, fail 18`, log `verifier/evidence/base-500e902-new-tests.log`. The `frontmatterOnce` failures are by assertion counts:
   `actual { analyses: 2, resolutions: 1 } expected { analyses: 1, resolutions: 1 }` (one edit and its refresh);
   `actual { analyses: 4, resolutions: 2 } expected { analyses: 3, resolutions: 1 }` (an edit that leaves the links alone: a second resolution at the base);
   `analyses 4 expected 3` with resolutions 2 for a link-bearing edit (same 2 resolutions as at head: the table's "1 / 1" row holds).
   So the table rows "2 -> 1 analyses" and "1 -> 0 link resolutions after an edit of the body" are true.
2. Evidence 2 (PERF-16), fc42656: `dependencyWatch.test.ts` passes (9 tests): a preview watches `notes` and `parts` only, every pattern `*`, no `**` pattern was ever
   opened; the folders follow the render; `watch: false` creates no watcher; an event of a file nothing depends on gives 0 refresh, 0 `canonicalPath`,
   0 `invalidate`, 0 render; a changed include gives `invalidate` 1 and one render; deleted/created dependency renders twice; deleted then recreated active
   document gives `setMissingSource` 1 and `recoverMissingSource` 1; a changed PlantUML include posts `previewPlantUmlIncludesChanged` once and renders nothing;
   two previews of one folder share one host watcher. "A linked target changed, resolved again from its folder watch alone" is in `frontmatterOnce.test.ts` (passes).
   Base 500e902 with the fixture's `sync` call guarded (copy in scratch only, `verifier/evidence/base-500e902-dependencyWatch-sync-guarded.log`):
   the first test fails by assertion `actual: [ '<temp root>' ] expected: [ '<root>\\notes', '<root>\\parts' ]` (one watcher on the whole root),
   host-without-watch and the others fail by assertion or missing API (`0 !== 1`, `0 !== 2`). Unguarded, 7 of them fail with
   `TypeError: session.dependencyWatch.sync is not a function` (the API is new), which is why the guarded run is also kept.
   Not delivered by design, judged by the body and not by the spec: changed image, missing image, missing include (the body says so under Known gaps and Autonomous decisions: true,
   `lastGoodDependencies`/`dependsOn` read `stage.dependencies`, unchanged semantics).
3. Round 2 fix, fc42656: `editLockReadyRace.test.ts` (4 tests) and `editLock.test.ts` pass at head; at the base, the two tests that need the new behaviour
   fail (`actual: undefined expected: true`), the two that pin the unchanged release pass. The log of round 2 (`requirements/tiers/log.md`) states the CI symptom
   `22 !== 21`; the work folder's `debugger/diagnosis.md` has the same assertion text from the CI log.
4. CI, fc42656: `gh pr checks 699 -R gsemet/markdown-okf-schema-studio`: 12 pass, 10 skipping, 0 fail (run 49023068522, `gh run view` headSha fc42656, success).
   Heavy run 49021501799: `gh run view` headSha 55b0cadf87ce94a7fe33548c90ffdffe247dd856, conclusion success, `integration (1)`, `(2)`, `(3)`, `acceptance (trust-security)`,
   `perf`, `stress (1)`, `stress (2)`, `embed`, `static-windows`, `visual*` all `success`. `git diff 55b0cad fc42656 --stat`: `CHANGELOG.md | 4 ++--` only. The PR is a draft.
5. Unit suite at fc42656: `node scripts/node-test.mjs unit "out/test/{build,core,host,host-memory,host-vscode,host-web,node-services,page,session,site}/**/*.test.js"`
   exit 0, `tests 6795, pass 6778, fail 0, skipped 17` (`verifier/evidence/head-unit-summary.log`).
6. Requirements, fc42656: `just requirements-lint` exit 0 (only pre-existing `W2` broken-link warnings in PALETTE-264 and REVIEW-226, files this branch does not touch),
   `just requirements-ids-check` exit 0: `check-requirement-ids: passed (1 ids added, 59 refs compared)`. `@implements_req LIFE-218` and `LIFE-044` are on
   `src/session/dependencyWatch.ts` (class `DependencyWatch`), the old `sessionFactory.ts` watch is gone; FMSCHEMA-043/063/073 markers stay in
   `features/frontmatter.ts` and `features/links.ts`. `requirements/tiers/log.md` has the entry `CR-607: ...` (round 1 and round 2). `CHANGELOG.md` line names `PR #699`.
7. Long gate: no long gate in the project's rules (`chantier rules` has no gate) and the Driver's ship line says `no long gate passed`; not run by me (no gate is named by the rules).
8. Body vs diff, code claims: Blast radius "the set is exactly what `concerns` answered before" is true (`dependencyWatch.sync`: active path, `lastGoodDependencies`, linked targets and their
   canonical form, PlantUML includes; `concerns` listed the same four). Known gaps and Autonomous decisions match the code (`invalidateLinks` on a linked-target event, save, click;
   `invalidateAllLinks` on a stem-index event and on an explicit refresh; no schema watcher).
9. Review: the Review box is unchecked; the Driver's log has `r3 approved at 55b0cad, committed as fc426560` and `r3 inspector approved at 55b0cadf...`.

## Claims failed

A. The description differs from the diff at the pushed head: a delivered change is unmentioned.
   `git diff origin/main...HEAD --stat` shows `src/core/state/editLock.ts`, `src/session/features/blockEdits.ts`, `test/core/state/editLock.test.ts`,
   `test/session/editLockReadyRace.test.ts` and `requirements/tiers/swrs/block-editing/SwRS-MDOKFSTUDIO-BLOCK-191.md` (a new behaviour: the first ready report of the
   render an edit opened on, before the page was ready, no longer releases the edit lock). `gh pr view 699 --json body` has no word on the edit lock, the ready
   report, BLOCK-191, or `editLockReadyRace`: grep for `lock|ready|BLOCK-191|editLock` in the posted body finds only the word "already" inside the unrelated Known gaps line on the first paint. The Summary says "What the preview shows does not change",
   the Blast radius names only the cache and the watch, and the Requirements bullet lists six requirements without BLOCK-191. The requirements log (round 2) does describe it, so the body's Details are what is missing.

## Wording

Wording: Details > Changes: (add a bullet) "" -> "- `src/core/state/editLock.ts`, `src/session/features/blockEdits.ts`: an edit that opens before the page has reported ready for its render keeps its lock through that first ready report (the page finishing its load, which says nothing about an editor the edit has not opened on the page); a later report with no open editor, a page already ready and a newer render release it as before. The render now carries its resolved links at once and is shown earlier, which exposed the old release (an edit lost to the next render, `22 !== 21` in the real-window editing step)."
Wording: Details > Changes > Requirements bullet: "LIFE-044, LIFE-143, DIAG-053, FMSCHEMA-043, FMSCHEMA-063 and FMSCHEMA-073 reworded, a new LIFE-218" -> "LIFE-044, LIFE-143, DIAG-053, FMSCHEMA-043, FMSCHEMA-063, FMSCHEMA-073 and BLOCK-191 reworded, a new LIFE-218"
Wording: Details > Changes > Tests bullet: "`frontmatterOnce.test.ts` and `dependencyWatch.test.ts` (new, with a fake watcher)" -> "`frontmatterOnce.test.ts`, `dependencyWatch.test.ts` (new, with a fake watcher) and `editLockReadyRace.test.ts` (new), a case added to `editLock.test.ts`"
Wording: Blast radius: "The cache and the narrower watch sit on the path of every render and every file event" -> "The cache and the narrower watch sit on the path of every render and every file event, and the edit lock fix on the path of every block edit"
Wording: Test plan: "- [ ] Local gates at `37d203f`: `just check` pass (format, compile, requirements lint, boundaries, limits, unit, contracts, security)" -> "- [x] Local gates at `55b0cad`: `just check` pass (resolver, 17 steps, before the push)" (37d203f is no longer in the branch history after the rebase)
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code)" -> "- [x] New or changed tests (they fail on the previous code)" (proof: item 1 to 3 above)
Wording: Test plan: "- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" -> "- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`" (proof: item 6)
Wording: Test plan: "- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`" -> "- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`"
Wording: Test plan: "- [ ] Evidence: before at `<sha7>`, after at `<sha7>`" -> "- [x] Evidence: before at `500e902`, after at `fc42656`" (unfilled placeholder left)
Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `fc42656`" (unfilled placeholder left; item 4)
Wording: Test plan: "- [ ] Review: approved at `<sha7>`" -> "- [x] Review: approved at `55b0cad`" and "- [ ] Verified at `<sha7>`" -> "- [ ] Verified at `fc42656`" once a pass says VERIFIED (placeholders left; the Driver's log has `r3 approved at 55b0cad, committed as fc426560`)
Wording: Details > Changes: "`src/session/features/frontmatter.ts`, `src/session/features/rendering.ts`:" -> "`src/session/features/frontmatter.ts`, `src/session/features/rendering.ts`, `src/session/features/links.ts`, `src/session/features/plantUml.ts`:" (the two files carry a call of `invalidateLinks` and `dependencyWatch.sync` that the bullet leaves out)

## Before and after

See `verifier/evidence/before-after.md`.

## Description pass at fc426560f369ee81ddaa358cd1801cb4f1197c48

Command: gh pr view 699 -R gsemet/markdown-okf-schema-studio --json title,body,headRefOid (headRefOid = fc426560...). Every Wording line above is applied in the posted body (edit-lock bullet, BLOCK-191, tests bullet, blast radius, test plan boxes filled and checked, links.ts and plantUml.ts). The body matches the diff stat at head (44 files). Verified box left unchecked on purpose. Internal references only in the last section. Proofs of the earlier pass stand at this unchanged head.

VERIFIED
