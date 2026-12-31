# CR-706 description pass: VERIFIED

Head: 8558425ac25589cf54cb1476c4aa690606036ed2
Judged: the body of https://github.com/gsemet/chantier/pull/769 as posted (short pass: D1-D5 and the earlier wording lines)
open: none
Wording: 1, below

## Claims

All judged at 8558425 (`8558425ac25589cf54cb1476c4aa690606036ed2`). The forge's body equals
`pr-body.md` (`gh pr view 769 --json headRefOid,body`, one blank line apart); head unchanged.

D1 PASS (8558425). "12521 to 12537 bytes and the 21 others shrink by 4 to 22 bytes", "no ceiling ...
raised": `verify.md` C22 and `verifier/brief-sizes.txt` (`dfb40f9` -> `8558425`), 22 rows, the same.

D2 PASS (8558425). "an old stored event actor and an old cost row type": the two added parametrized
cases in `test_board_activity_client.py` and `test_cost_receipt.py` (`git diff dfb40f9 8558425`).

D3 PASS (8558425), recorded now. Detached worktree of `dfb40f9` under `work/scratch` (removed
after), the head's test files copied in, `PYTHONPATH` on the base's `src` (`chantier.__file__`
printed from there).
- Two files (`verifier/d3-base-two-files.log`): 7 failed, 38 passed. The `chief-of-staff` actor case
  fails and its `site-manager` control passes; both cost row cases fail (the base prints the old
  label). Each failure is an assertion on the role's name or label.
- All 72 changed test files with the head's three helpers (`verifier/d3-base-changed-files.log`,
  `pytest -n auto`): 272 failed, 1271 passed; 63 files have a failure. The 9 with none
  (batch_end_routes, board_journal, board_needs, card_names, cost_shares_web, idle_slots,
  open_empty_batch, watch_idle, watch_stack) change docstrings, test names, made-up ids, "not in"
  checks or a list of removed card names, which pass on both.
So "they fail on the previous code" holds for the tests that check the change, not for every test
touched.

D4 PASS (8558425). The `SM` title line is under Autonomous decisions, "settled on the user's
behalf", and gone from Human decisions (`02-answers.md`, the Chief of Staff's section).

D5 PASS (8558425). "old command and role id are refused, and the message prefixes are the new ones
only": `verify.md` C2 (`brief chief-of-staff` unknown role); `git ls-tree 8558425 skills/` has
`site-manager` and no `chief-of-staff`; `git grep` for an old-name prefix in `skills hooks agents
com.github.copilot scripts types` at 8558425: no match (exit 1).

Earlier wording lines (8558425): the four are applied (`git diff --no-index
scratch/pr-body.checked-1.md pr-body.md`). CI: `gh pr checks 769`, six jobs `pass`. The five image
links answer 200 `image/png` and hash-equal their files in `verifier/evidence/` (re-downloaded to
`scratch/desc-images-2`); same bytes the previous pass opened and looked at, so not opened again.

## Wording

Wording: Test plan: "New or changed tests (they fail on the previous code):" -> "New or changed tests (they fail on the previous code: at `dfb40f9`, the added old-name cases and 63 of the 72 changed test files fail; the 9 others pass on both):"

## Aside, not about the description

`test_card_names.py` renames the historical list of removed card files (`chief-of-staff-any` to
`site-manager-any`, ...), so a stale reference to an old `chief-of-staff-*.md` card is no longer
caught by that guard. Read at 8558425; not probed.
