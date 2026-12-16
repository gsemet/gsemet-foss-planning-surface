# CR-617 verification

Head: 6d8f512b365b47b992e1d58972ee921b1fd33ee3

Logs: `work/verifier/` (head-unit-6d8f512.txt, base-red-bd4f187.txt, head-chromium-6d8f512.txt, defect-red-6d8f512.txt, req-lint-6d8f512.txt). The earlier 8587488 pass is superseded; every claim below is re-run at 6d8f512 (merge base bd4f1873).

## Claims

1. No render, at 6d8f512. `node scripts/node-test.mjs unit out/test/session/threadChangeSession.test.js out/test/core/comments/placementCheckCost.test.js out/test/core/comments/threadChangeDiagnostics.test.js out/test/core/protocol/hostToPage.test.js` after `tsc -p .`: tests 69, pass 68, fail 0, todo 1 (head-unit-6d8f512.txt). 37 `CR 617:` lines (create, move, retarget, reply, resolve, reopen, delete, with and without conf.py extensions, diagnostic above and below, Problems panel, diagnostic inside written lines still renders). The one todo is the 250 vs 1,000 block cost test (declared in the PR body). PROVEN.
2. Red on the base. Detached worktree of bd4f1873 (the CR's merge base) with only the head's test/session/threadChangeSession.test.ts and commentHarness.ts: `node scripts/node-test.mjs unit out/test/session/threadChangeSession.test.js` -> tests 47, pass 29, fail 18 (base-red-bd4f187.txt; tsc type errors on the missing `enabledMystExtensions`, JS still emitted). Same 18 as the 8587488 pass. Worktree removed, shared node_modules intact. PROVEN.
3. Same page as a full render. `node scripts/node-test.mjs breakout out/test/page/threadCreateInChromium.test.js out/test/page/threadChangeInChromium.test.js`: tests 35, pass 35, fail 0 (head-chromium-6d8f512.txt). PROVEN.
4. Deliberate defect (`text: moved ?? text` -> `text: text` in src/page/features/threadChange.ts, then `git checkout`, `git status` clean): threadChangeInChromium tests 26, pass 22, fail 4 (defect-red-6d8f512.txt). PROVEN.
5. Requirements: `just requirements-lint` exit 0 (req-lint-6d8f512.txt, "102 StRS checked, all parse"). `git diff bd4f1873...HEAD --stat` shows REVIEW-076, REVIEW-046, MYST-018, MYST-019, review index and log.md changed; `git merge-tree --write-tree HEAD origin/main` exit 0 (no conflict with current main). PROVEN.
6. CHANGELOG line (`git diff origin/main...HEAD -- CHANGELOG.md`): "perf: a comment action (create, reply, resolve, reopen, delete, move, retarget) under a `conf.py` that enables MyST extensions, and a diagnostic on or below the changed line, no longer render the whole document: the page is updated in place (#716)". Names both cases, has the PR number, no figure, no speed or memory claim, no CR or TODO reference (`grep TODO-FIGURES CHANGELOG.md src requirements`: empty). PROVEN.
7. Nothing else moved: `git diff bd4f1873 HEAD -- test/shared/perfKpi.ts` empty. Forge at 6d8f512: `gh pr checks 716` run 49855276431 all pass, heavy jobs skipping; PR mergeable, base main. Heavy run 49861305563 `in_progress` at my check, not waited on (as told). "before first push at 6d8f512: just check: pass" cited, not re-run. PROVEN for the PR run; the heavy run is open.
8. Gate: no long gate named in chantier.yaml; not run by me.
9. Rebase: origin/main is 3 commits ahead of the head (06ceb671, 15dee527, d07020af: requirements text rewrites, a table CSS fix, a test corpus); they touch no file of this CR and the merge is clean. Not a fault of the PR, but the head does not contain origin/main (note for the Driver).

## UNVERIFIED (named, not failed; the PR body states each)

- Campaign figures (`just perf-campaign --document 500k,2m,comments`, owner's machine): no baseline or after report. The body says so and gives the command; the CHANGELOG makes no figure claim. Per the Chief of Staff, not a fault.
- 250 vs 1,000 block cost test: `todo`.
- Five actions in editEqualityCorpus (not text edits).
- Web host: no equality test, host reads no conf.py (body states it, **UNVERIFIED**).

## PR description (work/pr-body.md, the version to post; title "perf: save a comment without rendering under a conf.py or a diagnostic")

Renders (sections, bullets, one fold-free body, no images). Matches the diff: mystRenderContext.ts, placementContext.ts, threadChanges.ts `send()` check removed, threadChangeDiagnostics.ts, `movedDiagnostics`, `DiagnosticsController.republish`, CHANGELOG with no figure. Known gaps carry all four gaps, including the web host and the unmeasured figures with the command. No internal reference, no `issue:` ticket needed. Checked boxes have proof (claims 1 to 7). Review box unchecked: no approved-pass claim made. No image.

Wording: Test plan: "- [ ] Local gates: unit, session and Chromium comment tests pass" -> "- [x] Local gates: unit, session and Chromium comment tests pass" (proof: claims 1 to 4 at 6d8f512)
Wording: Test plan: "- [ ] Review" -> "- [x] Review" (the Driver's note: r4 approved at 00ec066, committed as 6d8f512b; check only once the Driver confirms it in `log`)
Wording: Test plan: "- [x] CI green" -> "- [x] CI green (pull request run; the heavy run is still in progress)"
Wording: Impacts: "the host-to-page message gains an optional field" -> "the message from the host to the page gains an optional field" (plainer)

VERIFIED
