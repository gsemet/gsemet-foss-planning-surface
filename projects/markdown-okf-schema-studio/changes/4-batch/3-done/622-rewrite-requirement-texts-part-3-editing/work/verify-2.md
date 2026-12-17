# Verify CR-622, delta pass (move 7ec5282 -> 1413e6c -> 7531b8a)

Head: 7531b8a5bc0a5aed94c7ed38a0e1096f8c1f94a3

## Delta
- `git diff -U0` of the commit against its parent, hunk headers and index lines stripped, at 7ec5282 and at 7531b8a: identical (`cmp`: SAME), and the `--name-status` lists are identical; both 233 files, 2972+/2425-. Raw `patch-id` differs only because context lines changed with the new base (CR-618's two commits). Own diff unchanged. (judged 7531b8a)
- Worktree clean; `origin/main..HEAD` = 3 commits: CR-618's `22543b07`, `53a90672` and this commit.

## Checks at 7531b8a
- wording script: exit 0, `701 requirements checked, 269 warnings`; lines under editing: 0. origin/main (bc94f6d0) export: `697 checked, 410 warnings`, editing 141. So the bundle is 410 -> 269 now, not 409 -> 268.
- `okfreq validate requirements --check-links --project-root .`: `701 requirements, 0 errors, 34 warnings`.
- `just check-markers`: pass (595 in-force SwRS marked, 12 on baseline). `just requirements-ids-check`: passed (4 ids added, 71 refs compared).
- Title/description==heading/Normative text/section parse (`verifier/check-editing.py`, 156 files): only the 2 known regex false positives (StRS-EDIT-018, 019).
- CI `gh pr checks 719` at 7531b8a: all run jobs pass (checks, embed, report, security, visual-scope, visual 1-4, static, static-windows, viewer-graph); heavy jobs skipped by design.
- Posted body: headRefOid = 7531b8a, draft, base main. Test plan boxes cite 7531b8a / carried from 7ec5282; Review box backed by log (`approved at 06ceb671, committed as 7ec52829`, move note `rebased onto cr-618 53a9067 clean, head 7531b8a`). Known gaps holds the owner-review gap. Retargeted lines: diff shows 005#S1 x1, S3 x4, S4 x1, 045#S4 x4 = ten, matches. Pr-audit items 1-10 otherwise fine.

## Fault
- Body "Whole bundle: 409 warnings at the base, 268 at the head" is false at this head (410 and 269 against current origin/main and at 7531b8a). Stated fact false -> NOT VERIFIED.

Wording: Deliverables: "Whole bundle: 409 warnings at the base, 268 at the head" -> "Whole bundle: 410 warnings at the base, 269 at the head"
Wording: Known gaps: "" -> "The diff of this pull request also carries the two commits of the pull request below it in the stack (the raw YAML field undo fix and its test); they leave when it merges."
Wording: Changes: "(marker, comment and test-title lines only)" -> "(marker, comment and test-title lines only, for this change's own commit)"

NOT VERIFIED
