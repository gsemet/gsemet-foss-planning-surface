# Verify CR-641: NOT VERIFIED (1 failed claim: PR body review request)

Head: 096f32b699810005eb3ed1be4e907176c6c96140
Result: evidence 1-6 verified at this head; evidence 7 half failed.
Failed: PR body "The owner's review is requested on this pull request" (Evidence 7): `reviewRequests` is empty; the PR author is `gsemet`, the owner, so GitHub cannot request his review.
open: none other. Wording: 3, below.
Pass: normal; the Driver's claims (unit 7760 pass at 096f32b, check steps at 4bc0363) are theirs, not re-run here.

All commands ran in the CR worktree, clean before and after (`git status --short` empty). The brief asked for a detached scratch worktree; the card forbids creating a worktree, so the card won and the commands ran in the CR's own clean worktree, which stayed clean.

## 1. Diff of the StRS file (judged at 096f32b)
`git diff origin/main -- requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md` (origin/main = 7eb5b696, an ancestor of HEAD): 3 hunks. `approved_at` 2026-12-17T22:30:00+01:00 -> 2026-12-18T15:11:00+01:00; `verified.at` same change; one option line: "a single tilde pair and tildes in code stay literal" -> "three or more tildes, a single tilde between letters or digits, and tildes in code stay literal". No other line. PASS.

## 2. git grep (096f32b)
`git grep -n "a single tilde pair and tildes in code" -- requirements/tiers/strs` -> no output, rc=1. PASS.
`git grep -n "three or more tildes, a single tilde between letters or digits, and tildes in code stay literal" requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md` -> one line, 88. PASS.

## 3. Frontmatter (096f32b)
`req_lifecycle: approved`, `approved_by: gaetan@xeberon.net`, `approved_at: '2026-12-18T15:11:00+01:00'`, `verified.at: '2026-12-18T15:11:00+01:00'` (equal, offset +01:00). PASS.

## 4. Log (096f32b)
`grep -n "^## 2026-12-18" requirements/tiers/log.md` -> one heading, line 3. `git diff origin/main -- requirements/tiers/log.md`: 8 added lines, 0 removed; the new entry sits under the heading and above the earlier "GFM gaps follow-up" entry, which is untouched. It names the owner's agreement of 2026-12-18 ("Oui, approuvé", "Ok pour le 003"), the old and new lines, and the `ana@163.com` known limit. PASS.

## 5. Stat (096f32b)
`git diff --stat origin/main`: `requirements/tiers/log.md` (8 +) and `requirements/tiers/strs/gfm/StRS-MDOKFSTUDIO-GFM-003.md` (6 +-, 3 + 3 -). Two files, 11 insertions, 3 deletions. PASS.

## 6. requirements-update / requirements-lint (096f32b)
`just requirements-lint`: rc=0 (validate, log check, lint --check, update-coverage --check "0 files would change", main paths, wording 0 exceptions with 2 warnings on EDIT-139/140 titles in files this CR does not touch, check:diagrams all parse).
`just requirements-update` run twice: rc=0 both, "requirements-log: unchanged", "0 files updated", "0 indexes updated", "0 requirement OKF projections updated"; `git status --short` empty after each run. Warnings are in files this CR does not touch. PASS.
CI (forge, `gh pr checks 745`, run 50328299246, head 096f32b): static, static-windows, security, embed, viewer-graph, visual-scope pass; the other jobs are skipped by PR scope. PASS.
Driver's claims, not mine: unit 7760 pass at 096f32b; check steps at 4bc0363. `just preflight` not run, as ordered.

## 7. PR body on the forge (`gh pr view 745 --json body,reviewRequests,author,isDraft`)
- Section "Approved requirements changed" present, with old and new line. PASS.
- `reviewRequests`: `[]`; `gh api repos/gsemet/markdown-okf-schema-studio/pulls/745/requested_reviewers` -> `{"users":[],"teams":[]}`; `reviews`: `[]`. Author: `gsemet` (the owner). A PR author cannot be a requested reviewer, so the review request the guideline asks for did not happen and the body's sentence "The owner's review is requested on this pull request." is a stated fact with no proof. FAIL (NOT VERIFIED rule: a stated fact has no proof). Fix: reword the sentence to what is true (the owner opens and reviews this pull request himself; GitHub offers no review request on one's own pull request), or request the review from a non-author owner login if one exists.
- Known gaps names `ana@163.com`, matching the log entry and the rule of SwRS-MDOKFSTUDIO-GFM-013. PASS.
- Body vs diff: "One option line ... plus its approval stamp and a log entry. No SwRS, code or test changes." matches the diff. Table before/after matches the diff. `approved_at` 15:11+01:00 matches. Blast radius grade 1 plausible. PASS.
- Decisions: "Autonomous decisions" lists the `approved_at` value, consistent with the guideline "Approved requirements". No invented decision. PASS.
- Draft: true. Review box unchecked and no approved-pass claim in the body; the log/handoff note of the Inspector approval at 64e322e7 exists in the brief's notes.

## Wording
Wording: Test plan: "- [ ] Local gates: `just requirements-update` (a second run leaves no diff) and `just requirements-lint` passed at the round's head" -> "- [x] Local gates: `just requirements-update` (a second run leaves no diff) and `just requirements-lint` passed at 096f32b" (proof recorded above; the SHA is named)
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green" (forge check list at 096f32b above)
Wording: Test plan: "- [ ] New or changed tests (they fail on the previous code): none, requirements only" -> "- [x] New or changed tests (they fail on the previous code): none, requirements only" (diff shows no test file)
