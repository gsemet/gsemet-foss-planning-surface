Head: d18e1417bb4c7ae2a66a9dc379b5fb1081d8f10c

Judged at d18e141 (worktree HEAD = PR 652 head; origin/main dc6771a = merge-base). `npm run compile` + `npm run bundle` ok.
`git diff 753271c d18e141 --stat`: CHANGELOG.md, requirements/tiers/log.md, SwRS TRUST-012 and a trust test (all from main's rebase); no CR-571 src/ or test/ file moved.

1. Placement, repair, session units at d18e141: `node scripts/node-test.mjs unit out/test/core/comments/inFilePlacement.test.js out/test/core/comments/inFileRepair.test.js out/test/session/commentRepairOnSave.test.js` -> tests 38, pass 38, fail 0.
2. Real comment in Chromium at d18e141: `node scripts/node-test.mjs unit out/test/page/commentInContainerInChromium.test.js` -> tests 18, pass 18, fail 0, incl. "a comment on a whole heading is written after its # marks and highlights the heading text".
3. Integration `comment-write` (real VS Code): carried from f8cb664: test/integration/commentWrite.test.ts and CR src unchanged since (range-diff, diff above); heavy CI jobs skipped at the head.
4. `just requirements-lint` at d18e141 -> LINT=0 ("main paths: 99 StRS checked, 658 SwRS citations, all valid"; "use case diagrams: 97 StRS checked, all parse"). The earlier blank-line failure is fixed.
5. `just requirements-ids-check` -> "check-requirement-ids: passed (1 ids added, 23 refs compared)".
6. REVIEW-232 absent: `git rev-list origin/main..HEAD` = 4 commits (3 CR-573 + d18e141); for each, `git show <c> | grep -c '^+.*REVIEW-232'` -> 0 0 0 0; `git grep -c REVIEW-232 HEAD` -> no match.
7. CI `gh pr checks 652` (run 48318743545) at d18e141: static, static-windows, security, viewer-graph, visual, visual-2, visual-3, visual-4, report, checks pass; integration, acceptance, perf, stress skipped.
8. PR body vs spec: Goal (marker after # marks, line above untouched), selection rule, repair on save only, nothing else changed, showComments off no write, untrusted ok, SwRS updated/added, CHANGELOG, "Fixes #636", Known gaps honest (heavy jobs not run, tests not run on a base build). All match the spec and the checks above.
   Note for the Driver: the body POSTED on the PR (`gh pr view 652 --json body`) still has the f8cb664 wording on two lines (Review, CI green); work/pr-body.md has the d18e141 wording. Only those lines differ (diff lines 42-43); every posted statement remains true. Repost pr-body.md.

VERIFIED

## Description pass with screenshots (judged at d18e1417bb4c7ae2a66a9dc379b5fb1081d8f10c)

Command: gh pr view 652 -R gsemet/markdown-okf-schema-studio --json body; curl -sL each of the 4 user-attachments URLs (all 200 image/png); sha256sum of each against work/verifier/evidence/heading-comment-{before,after}-{light,dark}.png: all four identical. Opened each of the four uploaded images as an image: made-up document text only, no username, no home folder.
- Template sections all present, Impacts holds before/after (light and dark) and says the rendered preview is unchanged, markdown shown above each preview: meets pull-request.guidelines.md (Impacts, screenshots).
- Claims hold: code unchanged at d18e141 (VERIFIED above), CI list and Review notes match the task notes, Known gaps listed.
Wording: Test plan: "Review (inspector approved r3 at 970f3d0; r4 and r5 checked by the Driver, pure rename and a log blank line, committed as f8cb664; the rebase on origin/main resolved one CHANGELOG conflict and added a log blank line, move 753271c..d18e141 approved by the inspector at d18e141)" -> "Review (approved by review at d18e141, after the rebase on origin/main that resolved one CHANGELOG conflict)"
VERIFIED
