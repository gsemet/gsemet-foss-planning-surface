# CR-692 description pass (PR 750, as posted)

Result: NOT VERIFIED
Head: 129930463329c37f593bb51de5f1b95b2da1904e
Failed, "Checked boxes": "New or changed tests (they fail on the previous code)" is checked with no recorded proof.
open: that claim

The full pass's proof stays in `verify.md`. This pass read the posted text only and ran no test.

## Failed

Checked boxes (1299304): FAILED. The box `- [x] New or changed tests (they fail on the previous code)` has no recorded proof that they fail.
- `verify.md` records one test run, `test_brief_bytes.py -k brief_starts`, "at head and at base, 22 passed each": nothing fails there.
- `grep -rniE "previous code|fails? on|failed|red on|at (the )?base"` over the CR folder's md, txt, json and py files (the body left out) finds only the template's own text and unrelated page text. `work/coder/r1.md` records a gate pass (797 passed), no run on the base.
- The green `just check` jobs (`gh pr checks 750`) show the tests pass at the head only.
Way out, either one: run the new and changed tests with the base's code (f3b8c68), record the command, the failures and both SHAs where this pass can read them (`work/verifier/evidence/`), and keep the box; or uncheck it and post again.

## Held

Head (1299304): `gh pr view 750 --json headRefOid` and the worktree's `rev-parse HEAD` give 129930463329c37f593bb51de5f1b95b2da1904e; `status --short` is empty. No `STALE` mark.

Posted text (1299304): `gh pr view 750 --json body` differs from `work/pr-body.md` by one trailing blank line; the file equals `work/scratch/pr-body.checked-1.md`.

Render (1299304): `gh api repos/gsemet/chantier/pulls/750` `body_html` holds 10 `h2`, 1 `table`, 1 `details` with its `summary`, 6 checkboxes, no `img`. No image, so no look. No empty section; no `issue:` line, so no Issues References.

Diff (1299304): `git diff f3b8c68 1299304` read against Summary, Deliverables, Changes and Impacts: nothing claimed is missing from the diff, nothing delivered is left unmentioned beyond the wording below.

Byte table (1299304): its seven rows equal `verify.md` C9 and `verifier/evidence/help-bytes.txt`, `brief-bytes.txt`.

Other boxes (1299304): Local gates "None" follows the project's rule that the PR's CI is the pre-push gate; Evidence: `verifier/evidence/before-after.md` names f3b8c68 and 1299304; Review: `log CR-692` has `r1 inspector approved at f3b8c68` and `r1 approved at f3b8c68, committed as 1299304...`; Verified: `verdict VERIFIED head=1299304...`; CI green: `gh pr checks 750`, all six jobs `pass`.

Gaps (1299304): `verify.md` has no `UNVERIFIED` claim; `before-after.md` names no uncaptured pair; the Inspector's one minor (`inspector-r1.json`) is under Known gaps.

Decisions (1299304): `remote-driver` and `elsewhere:` match `verify.md` C7 and "Beyond the specification"; the four Human decisions match `02-answers.md` in content (their attribution: see wording).

## Wording (no effect on the verdict)

Wording: Deliverables: "`take`, `round`, `handoff` and a Driver's brief print one `template:` line: the project's own PR or MR template, or the shipped one." -> "For a CR that opens a PR, `take`, `round`, `handoff` and a Driver's brief print one `template:` line: the project's own PR or MR template, or the shipped one."
Wording: Deliverables: "Bytes before (base) and after:" -> "Bytes before (`f3b8c68`) and after (`1299304`):"
Wording: Known gaps: "`just scenario` passed on Ubuntu in CI." -> "`just scenario` passed on Ubuntu in CI at `1299304`."
Wording: Human decisions: "" -> "The user asked for the advisors' recommendations on the open points; these are the ones applied:"
