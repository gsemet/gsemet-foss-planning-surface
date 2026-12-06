# Verify CR-550 PR description (posted, PR #613), pass 2

Head: 85c757fca7d87ca07c1b7c989f595bd5002dab8b

Only the posted description was judged, at 85c757fc (`gh pr view 613 --json body,headRefOid,commits,baseRefName` -> head 85c757fc, base main, draft). The code verdict in verify.md is not reopened.

## Failed

1. No "Autonomous decisions" section, although decisions were taken without the owner. 85c757fc.
   - Rule: `.agents/guidelines/pull-request.guidelines.md`, "PR body for an external reader": "A decision an agent took without the user is listed in the PR body under "Autonomous decisions"." Same in chantier `pr-template.md` (the project template is silent on it).
   - `gh pr view 613 --json body -q .body | grep -c -i autonomous` -> `0`; same grep on work/pr-body.md -> no line.
   - Decisions on record: `chantier log CR-550`, 16:48:09 "decisions: D4 re-scoped to runner exits after manifest + names last step + root-gone watchdog; no .vscode-test cache; Q1 keep legacy single-artifact branch; Q2 one default-gallery dispatch if cheap". `02-answers.md` (answered by an agent, not the owner): stress step timeout 25 minutes, three dispatches as proof, integration limits unchanged, pre-split runs refused; second round: legacy single artifact kept, no default-gallery run before merge.
   - The earlier description passes, this one's predecessor included, did not check this rule.
   - Fix: add an "Autonomous decisions" section, one bullet each with its reason, without role names or ids. For example: stress test step limited to 25 minutes inside the job's 30; integration job and step limits unchanged; runs made before the split are refused and Pages uses its fallback; the older single-artifact layout stays accepted (out of scope); the gallery and site from three parts are left to the first heavy run on `main`; the hang is fixed by an explicit runner exit plus a root-process-gone watchdog; no `.vscode-test` cache added.

## Holds

2. Stacking, the previous failure: fixed. `gh pr list` -> #612 OPEN, head e0349df3, base the branch of #616; #616 OPEN, head 0f18d935, base main. `git log --oneline e0349df3..HEAD` -> `5ecb8d85`, `85c757fc`, the two commits the body names. The PR's 6 commits are those two plus 0f18d935 (#616) and 1193bad2, 5f833a94, e0349df3 (#612).
3. Template: Summary, Deliverables, Changes, Impacts ("CI only. No visual change."), Blast radius (Grade 3 with reason), Test plan, Known gaps. No CR, plan or task id, no role name, no image.
4. Summary figures (621 s, 440 s, 900 s) are the specification's "Goal" figures.
5. Tests box: verify.md claims 3-4 pass. Failing on the previous code was not run: `integrationRunEnd.test.ts` imports modules new in this diff (carried from pass 1).
6. Requirements and changelog boxes: `git diff --stat e0349df3..HEAD` holds CORE-076 and `requirements/tiers/log.md`, no `CHANGELOG.md`.
7. Local gates box: `chantier log CR-550` 21:23:57 "before first push at 85c757f: just check: pass".
8. Heavy dispatch box (47703676643): verify.md claims 6-13 match.
9. Repeated runs box: verify.md claim 15, carried from 4dc0835; the SHA is named.
10. CI green box: `gh pr checks 613` -> 11 pass, 10 skipping, run 47703672474 (head 85c757fc, verify.md claim 5).
11. Review box: checked, no SHA; the project template has a bare "Review". The review happened: log 19:39:11, move approved at 4dc0835, then clean rebases with an identical patch (verify.md claim 1). Suggested, not failing: "Review: approved at 4dc0835, carried (clean rebases, identical patch)".
12. Known gaps: visual red (claim 14), one heavy run at the head, gallery and site unproven, earlier red runs, inferred hang cause, legacy layout. No UNVERIFIED or STALE mark is left.

NOT VERIFIED
