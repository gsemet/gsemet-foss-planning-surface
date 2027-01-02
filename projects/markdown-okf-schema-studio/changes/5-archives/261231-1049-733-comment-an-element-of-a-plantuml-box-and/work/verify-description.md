# CR-733 description pass (PR 906, posted text)

Result: VERIFIED. The posted body passes; 5 wording items, none blocking.
Head: 823eda0614a92ae5cba47355f7b2239620810a86
open: C15 heavy-run clause stays UNVERIFIED at this head (verify.md); the body says so under Known gaps.
Scope: the lines changed since the body that passed at b1374aa; the rest is carried.

## Posted text

- `gh pr view 906` at 823eda0: `headRefOid` 823eda0614a92ae5cba47355f7b2239620810a86, draft, `MERGEABLE`, base the branch of PR 912. Body equals `pr-body.md` and `scratch/pr-body.checked-1.md` (one trailing blank line aside). Title unchanged.
- Delta: GraphQL `userContentEdits`, edit of 2026-12-31T10:28:02Z against 2026-12-30T21:04:32Z (`scratch/pr906-edits.json`): Approved requirements lead, pictures caption, three Test plan lines changed or ticked, one new checkbox, one new Known gaps bullet.
- Unchanged lines: carried from b1374aa (`verifier/verify-b1374aa.md`, "PR description"): same patch (`git range-diff 9108e58..b1374aa 6294c23..823eda0`: commits 2 and 3 `=`, commit 1 differs by `CHANGELOG.md` context only).
- The three wording items of the b1374aa pass are applied: Local gates unticked, "did not pass as a whole", the heavy run sentence rewritten.

## Changed lines, judged at 823eda0

- Approved requirements: `git diff 6294c23..823eda0 -- requirements/tiers/strs` shows the two sentences word for word as posted, no other authored text; `approved_at` set again. Owner approval: specification decision 8 and `02-answers.md` Q8 and Q12 (2026-12-27), relayed by the Chief of Staff on 2026-12-30 (this pass's prompt). The checkbox is proven by the same.
- Pictures: `gh api .../git/trees/a651be8` blob SHAs equal `git hash-object` of the six files in `verifier/evidence/`; branch `...-assets` holds the commit. Same bytes as looked at before; not reopened.
- "New or changed tests": `passed: real-input/comment-plantuml` in the `integration (2)` logs of heavy runs 52553164928 (78337cd), 52566495965 (1258c04, 3559 ms) and 52836096092 (b1374aa). Run 52828038223 (3eb0c17) was cancelled whole.
- Review: `log CR-733`: inspector approved at b1374aa; "move b1374aa..823eda0 (conflict: CHANGELOG) only context changed"; range-diff above agrees.
- CI green: run 52943025454, `headSha` 823eda0, success; real VS Code jobs (integration, acceptance, stress, perf) skipped, as posted.
- Local gates, unticked: `gates/pre-push-check.log`: 9860 pass, 1 fail (`CR 733 C4` timing test), the other steps passed.
- Known gaps, new bullet: `gh run list --branch`: the only run at 823eda0 is the pull request one. Run 52836096092 failed `static`, `integration (1)`, `acceptance (table-editing)` (and the `report`, `checks` aggregates); log: `checkbox-toggle` and `table-005-s1` both "Timed out". Cause: `verify.md`, "The two timeouts".
- Gaps left out, decisions invented or dropped: none found. No `issue:` line in the CR. No image or line added that names a user or home folder.

## Wording

Wording: Approved requirements changed: "This pull request is stacked on the pull request below it and is at 823eda0." -> ""
Wording: Impacts: "captured before the last rebases of the change" -> "captured at 68d5de9 (before) and 78337cd (after), before the last rebases of the change"
Wording: Test plan: "passed in the heavy CI runs of this change before the restack (see Known gaps for the other steps)" -> "passed in the heavy CI runs (the real VS Code jobs) at 78337cd, 1258c04 and b1374aa, before the last rebase (see Known gaps for what failed in the last one)"
Wording: Test plan: "Review: diff approved; at 823eda0 (carried from b1374aa), the restack changing only `CHANGELOG.md` context" -> "Review: diff approved at 823eda0 (carried from b1374aa: the last rebase changed only `CHANGELOG.md` context)"
Wording: Known gaps: "the last one of this change before the restack was red" -> "the last one of this change, at b1374aa before the last rebase, was red"
