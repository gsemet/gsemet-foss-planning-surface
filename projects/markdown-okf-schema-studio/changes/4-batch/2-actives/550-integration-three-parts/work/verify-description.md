# Verify CR-550 PR description (posted, PR #613)

Head: ce1f7321482d27531f0993f6d07a4c4d4307b677

Read with `gh pr view 613 --json body,headRefOid,isDraft`: headRefOid ce1f7321482d27531f0993f6d07a4c4d4307b677, draft. Judged at that SHA.

1. Template: sections Summary, Deliverables, Changes, Impacts, Blast radius (Grade 3 + reason), Test plan, Known gaps match .github/PULL_REQUEST_TEMPLATE.md. No CR/backlog/plan/task id and no role name as doer in the body; no Internal references section needed. SwRS CORE-076 is a product requirement id, not an internal one.
2. Diff vs claims (`git diff --stat origin/main...HEAD`, 26 files; `git diff` of ci.yml/pages.yml): matrix [1,2,3]; stress test step `timeout-minutes: 25` then "Collect hang diagnostics" `if: always()` `just ci-hang-dump` then upload (ci.yml 638/645-648); `usage: just ci-integration [1|2|3]; got '$part'` `exit 2` (justfile 522); merge-integration-parts.mjs, select_e2e_run.py, runner files (runnerExit, launchWatchdog with grace poll, reload-suite, scenarioLog), docs, CONTRIBUTING, SwRS CORE-076, requirements/tiers/log.md all in the diff. Real-input line format is pinned in test/build/integrationRunEnd.test.ts lines 18, 22. No CHANGELOG diff, consistent with "No user-facing change".
3. Heavy runs: `gh run view <id> --json conclusion,headSha,jobs` for 47685468351, 47685476968, 47685485970: each success at ce1f732. Legs: int(1) 7m46/8m00/7m34, int(2) 9m02/9m34/8m10, int(3) 3m23/3m27/3m33; matches "7m34-8m00, 8m10-9m34, 3m23-3m33". stress (1)/(2) and report success. Trusted launch 6m49-7m01, no LAUNCH TIMEOUT (0,0,0), 99 real-input lines, report merging three parts, hang-dump step: proof in work/verify.md claims 8-12 at ce1f732.
4. Checked boxes: New tests (test files in diff, verify.md 2-3); Requirements (SwRS + log in diff); Changelog; Local gates `just check` at ce1f732 (handback note "before first push at ce1f732: just check: pass"; Windows stages wording stated); Heavy dispatches (claim 3); CI green at ce1f732 (handback note `gh pr checks 613`).
5. Review box: `$CHANTIER log CR-550`: "r2 inspector approved at 06ff19a0..." and "r2 approved at 06ff19a0, committed as ce1f7321"; box plain "Review" as in the template.
6. Known gaps: lists the default-gallery site not proven (verify.md Q2), the two earlier red runs at e2cc4d9 (verify.md "Known"), the inferred hang cause, and legacy layout accepted. No UNVERIFIED mark, no STALE mark.
7. Background figures (621 s, about 440 s, past 900 s): from the spec/intake (estimated from logs); framed as context, not proven by this pass.

Not proven here, and not claimed as fact beyond the diff: "Pages builds the site through its fallback" (pages.yml diff is a comment only; stated as the cost of the known gap).

VERIFIED
