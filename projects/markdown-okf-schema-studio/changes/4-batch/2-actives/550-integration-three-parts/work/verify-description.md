# Verify CR-550 PR description (posted, PR #613)

Head: 85c757fca7d87ca07c1b7c989f595bd5002dab8b

Only the posted description was judged, at 85c757fc. The code verdict in verify.md (same head) is not reopened.

## Failed

1. The description leaves out most of what the PR delivers as posted. 85c757fc.
   - `gh api repos/gsemet/markdown-okf-schema-studio/pulls/613` -> `base: main, commits: 6, files: 48, stack: null`.
   - `gh pr view 613 --json commits` -> `0f18d935` (slow-autosave save tests), `1193bad2`, `5f833a94`, `e0349df3` (performance job), then `5ecb8d85`, `85c757fc` (this change).
   - The first four belong to the open PRs #616 and #612 (`gh pr list`: both OPEN, heads 0f18d935 and e0349df3).
   - `git diff --stat e0349df3..HEAD` -> 26 files for this change; the PR shows 48. `git diff --stat origin/main...HEAD` includes `src/page/modules/commentCompose.ts`, `src/session/features/comments.ts`, `test/integration/perfKpiCampaign.ts`, a new SwRS REVIEW-231, none mentioned.
   - The body never says it is stacked on another PR. "CI only" and the Changes list read as the whole diff. Merging #613 into main as it stands would also merge #616 and #612.
   - Fix, either: set the PR's base to the branch below so it shows its own two commits (stacked-prs.guidelines.md, "How a stack works"); or say at the top of the body that it sits on #612 (itself on #616), that the diff holds their commits until they merge, and which two commits are this change.

## Holds

2. Template and ids. Sections Summary, Deliverables, Changes, Impacts, Blast radius (Grade 3 with reason), Test plan, Known gaps. No CR, plan or task id, no role name; no Internal references section needed (SwRS CORE-076 is a product requirement id). Plain markdown, no image.
3. Heavy dispatch box (run 47703676643): legs 7m48/8m25/3m22, no `LAUNCH TIMEOUT`, 422 s, report merged, stress dumps, 99 real-input lines, perf green, red on `visual` alone: matches verify.md claims 6-13.
4. Repeated runs box: matches verify.md claim 15 (carried from 4dc0835).
5. "`just check` passed at 85c757f": `chantier handoff CR-550` note "before first push at 85c757f: just check: pass".
6. "CI green at 85c757f": `gh pr checks 613` -> 11 pass, 10 skipping, run 47703672474.
7. Tests box: verify.md claims 3-4 pass; `integrationRunEnd.test.ts` imports `runnerExit` and `scenarioLog`, new in this diff, so it cannot pass on the previous code. Requirements and changelog boxes: CORE-076 and log in the diff, `CHANGELOG.md` not.
8. Changes: `git diff e0349df3..HEAD -- justfile .github/workflows/ci.yml` shows matrix `[1, 2, 3]`, `timeout-minutes: 25`, `ci-hang-dump` with `if: always()`, usage `[1|2|3]` with `exit 2`.
9. Known gaps: visual red (claim 14), one heavy run at the head, default-gallery site unproven, earlier flaky runs, inferred hang cause, legacy layout.
10. Review box: plain `Review`, no SHA. `chantier log CR-550`: inspector approved the move at 4dc0835; later rebases (b9affae, 85c757f) are clean, patch identical (verify.md claim 1). Suggested, not failing: write "Review: approved at 4dc0835, carried (clean rebases, identical patch)".

Note for the Driver: `handoff` now names `cr-559-...` as the base branch, while HEAD sits on e0349df3 (the performance job branch).

NOT VERIFIED
