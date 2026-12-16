# CR-617 verification

Head: 53283d78330df4281b743479a409053fcdd8b8ba

Previous pass: VERIFIED at 6d8f512 (old base bd4f1873). Move 6d8f512..53283d7 is a clean rebase onto origin/main 06ceb671 (merge base = origin/main, `git merge-base HEAD origin/main` = 06ceb67154b1). `git diff origin/main...HEAD --stat`: 28 files, the CR's own (src/core/comments, render, session features, page threadChange, 4 SwRS, log.md, CHANGELOG, tests). Logs in `work/verifier/*-53283d7.txt` and `base-red-06ceb67.txt`. All claims re-run at 53283d7.

## Claims (judged at 53283d7)

1. No render. `tsc -p .` clean, then `node scripts/node-test.mjs unit out/test/session/threadChangeSession.test.js out/test/core/comments/placementCheckCost.test.js out/test/core/comments/threadChangeDiagnostics.test.js out/test/core/protocol/hostToPage.test.js`: tests 69, pass 68, fail 0, todo 1; 37 `CR 617:` lines (head-unit-53283d7.txt). The todo is the 250 vs 1,000 block cost test, declared in the body. PROVEN.
2. Red on the base. Detached worktree of origin/main 06ceb671 with only the head's test/session/threadChangeSession.test.ts and commentHarness.ts: tsc type errors (missing `enabledMystExtensions`), then `node scripts/node-test.mjs unit out/test/session/threadChangeSession.test.js`: tests 47, pass 29, fail 18 (base-red-06ceb67.txt). Worktree removed (`git worktree list` has no entry; folder gone); head's node_modules intact (539 entries). PROVEN.
3. Same page as a full render. `node scripts/node-test.mjs breakout out/test/page/threadCreateInChromium.test.js out/test/page/threadChangeInChromium.test.js`: tests 35, pass 35, fail 0 (head-chromium-53283d7.txt). PROVEN.
4. Deliberate defect: src/page/features/threadChange.ts line 199 `text: moved ?? text,` -> `text: text,`; threadChangeInChromium: tests 26, pass 22, fail 4 (defect-red-53283d7.txt). Restored with `git checkout`, rebuilt, `git status --short` empty, HEAD unchanged. PROVEN.
5. Requirements: `just requirements-lint` exit 0, "103 StRS checked, all parse" (req-lint-53283d7.txt). REVIEW-076, REVIEW-046, MYST-018, MYST-019, review index and log.md are in the diff. PROVEN.
6. CHANGELOG: 3 added lines in `git diff origin/main...HEAD --stat`, unchanged by the rebase (carried from 6d8f512: patch identical, no conflict); no figure claim. PROVEN.
7. Forge at 53283d7: `gh pr view 716`: headRefOid = 53283d78..., base main, MERGEABLE. `gh pr checks 716` (run 49863698066): viewer-graph, embed, visual-scope, security pass; static, static-windows, visual, visual-2/3/4 still pending; heavy jobs skipping. CI is NOT yet green at this head. Heavy run in progress, not waited on (as told). Gate: no long gate passed at 53283d7 per the Driver's ship note; none named in chantier.yaml; not run by me.
8. Review: `chantier log CR-617` has the approved pass at 00ec066 committed as 6d8f512b and a "verifier VERIFIED at 6d8f512" note, but no note of an approved pass or `carried from` at 53283d7. The Review box must stay unchecked until the Driver logs it.

## UNVERIFIED (named, stated in the body, not a fault)

- Campaign figures (`just perf-campaign --document 500k,2m,comments`): no baseline or after report.
- 250 vs 1,000 block cost test: `todo`.
- Five actions are not in editEqualityCorpus.
- Web host: no equality test.

## PR description (work/pr-body.md)

Renders (sections, bullets, no images, no fold). Matches the diff at 53283d7 (same patch as at 6d8f512). Known gaps lists all four gaps with the command. No internal reference, no `issue:` ticket. One fault: "CI green" is checked while the PR run at the head is still pending (see Wording). Review and Local gates unchecked, as they should be until recorded.

Wording: Test plan: "- [x] CI green" -> "- [ ] CI green"
Wording: Test plan: "- [ ] Local gates: unit, session and Chromium comment tests pass" -> "- [x] Local gates: unit, session and Chromium comment tests pass" (proof: claims 1 to 4 at 53283d7)
Wording: Impacts: "the host-to-page message gains an optional field" -> "the message from the host to the page gains an optional field"

VERIFIED

## Description pass at 53283d7 (posted body of PR 716, `gh pr view 716 --json body`)

Judged at 53283d78330df4281b743479a409053fcdd8b8ba. Renders; matches the 28-file diff (mystRenderContext, placementContext, threadChangeDiagnostics, movedDiagnostics in hostToPage, DiagnosticsController.republish, CHANGELOG perf line with no figure, 4 SwRS). Known gaps name the four gaps (figures with `just perf-campaign --document 500k,2m,comments`, todo cost test, web host, equality corpus). Boxes: tests/gates backed by claims 1 to 4; requirements by claim 5; changelog by claim 6; CI green by log note "PR run 49863698066 green; heavy run 49863730568 green" and `gh pr checks 716` (all pass or skipping); Review by log note "r4 approved at 53283d7 (carried from 6d8f512...)". No internal reference, no issue ticket needed.
Wording: 0
VERIFIED
