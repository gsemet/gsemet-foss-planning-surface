# Verify CR-641 description: VERIFIED

Head: 096f32b699810005eb3ed1be4e907176c6c96140
Result: the posted body (PR 745, draft) holds against the facts; the one failed item of the earlier pass is fixed.
open: none. Wording: 1, below.

Judged at 096f32b (the pushed head, `git rev-parse HEAD` and `headRefOid` agree). Posted text read with `gh pr view 745 --repo gsemet/markdown-okf-schema-studio --json body,reviewRequests,author,headRefOid,isDraft`. It equals work/pr-body.md except a trailing newline (`diff` -> "55d54").

## Checks
- Owner sentence: body says "The owner opened this pull request, so GitHub cannot list them as a requested reviewer". Forge: `author.login` = gsemet (the owner), `reviewRequests` = []. True; the earlier failure (a review "requested") is gone. PASS.
- Approved requirements section vs diff (`git diff origin/main...HEAD`): old line "a single tilde pair and tildes in code stay literal" and new line "three or more tildes, a single tilde between letters or digits, and tildes in code stay literal" both match the changed line 88 of StRS-MDOKFSTUDIO-GFM-003.md; `approved_at` and `verified.at` 2026-12-18T15:11:00+01:00 match; two files (log.md +8, the StRS -3/+3), no SwRS, code or test file: matches "Deliverables". PASS.
- Test plan boxes: New or changed tests none: diff has no test file. Local gates requirements-update/lint at 096f32b: verify.md section 6 (rc=0, no diff on a second run); unit 7760 pass at 096f32b: Driver note in `chantier log CR-641` (15:54:10Z), the Driver's claim, not re-run here. Review at 096f32b (carried from 64e322e): log note 15:59:02Z "inspector approved at 096f32b (carried from 64e322e)". CI green at 096f32b: `gh pr checks 745` run 50328299246: static, static-windows, security, embed, viewer-graph, visual-scope pass, the rest skipping by PR scope. PASS.
- Internal references: no CR, batch, round, order, role or `.agents/changes/` path in the body. PASS.
- Known gaps: (1) `ana@163.com` matches the log entry in the diff (log.md line "Known limit ... ana@163.com") and SwRS-MDOKFSTUDIO-GFM-013. (2) preflight bullet: out/reports/check/unit.log in the worktree ends with "Error: out/embed/host/ is not built ... error: recipe `unit` failed on line 186", from `cfmSpec.browser.test.js`; the other check logs there (check-boundaries, check-browser, check-exports, check-limits, check-markers, check-settings, compile, contracts, embed-api-check, release-notes-check, requirements-lint, security) end passed. Consistent with the bullet. The 7760/0 figure is the Driver's claim (log note), not re-run here. PASS.
- Rendering: headings, a table, bullets, checkboxes; no image. PASS.
- Draft state, no Review box checked as "approved" beyond the carried note recorded above. PASS.

## Wording
Wording: Approved requirements changed: "the agreement is recorded in the change specification" -> "the agreement is recorded in the log entry of `requirements/tiers/log.md`" (the specification is outside the repository; the log entry quotes the owner's answers and is in the diff)
