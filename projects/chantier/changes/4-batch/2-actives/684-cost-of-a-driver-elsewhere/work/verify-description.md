# CR-684 description check (PR 744, as posted), second pass

Result: VERIFIED. The failed item is fixed and the four wording lines are applied.
Head: 268c91a915080b6b57c90ebc2c2bd5215a4b8e60
open: none
The code claims of `verify.md` are not re-judged; its C8 stays UNVERIFIED and the body says so.

## Autonomous decisions: the missing decision is posted

Judged at `268c91a915080b6b57c90ebc2c2bd5215a4b8e60`.

- `gh pr view 744`: a fourth bullet, "A later send does not drop what an earlier one held: calls
  already received are kept when the Driver's machine can no longer read them (a transcript gone),
  and a call in both counts once."
- It matches `commands/cost/sent_rows.py`, `merged` (lines 44-67), and
  `tests/test_driver_elsewhere_cost.py:225`.

## Change since the first pass

- `git diff --no-index --ignore-blank-lines --ignore-space-at-eol scratch/pr-body.checked-1.md
  scratch/pr-body.posted-2.md`: only that bullet and the four wording replacements (two in
  Deliverables, one in Blast radius, one new bullet in Known gaps). The rest is carried from the
  first pass, same head.
- The new Known gaps bullet (2,000,000 bytes): `commands/cost/sent.py:21`, `TOO_LARGE = 2_000_000`.
- `body_html`: sections, lists, both text blocks, fold and task list render. No image. No user name
  or home folder in the text.
- `git rev-parse HEAD` in the worktree and the PR's `headRefOid`: `268c91a`; worktree clean.
- `gh pr checks 744`: 6 of 6 jobs pass, so the "CI green at `268c91a`" box still holds.

## Wording

None left.
