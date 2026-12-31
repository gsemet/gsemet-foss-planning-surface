# Description pass CR-707, PR 771: NOT VERIFIED

Result: NOT VERIFIED (two items of the posted text).
Head: 9266ed68cc5d19af58185f6aa9149bcca5f454b8
Failed: Known gaps, chained start "fires only when CI turns red or is unread": differs from the diff.
Failed: Human decisions: choices the user confirmed are missing.
Wording: 2, below. Everything else in the posted text passes.

Judged: the body of https://github.com/gsemet/chantier/pull/771 as posted, equal to `pr-body.md`
and to `scratch/pr-body.checked-1.md` (diff and cmp, no difference), at 9266ed6.

## Failed

F1. Known gaps, 4th bullet: "A chained start fires only when CI turns red or is unread after a
verdict (a re-run, a carried verdict, or during the closing), since CI is read before the
verification."

The diff reads no CI at all. `rails_proven.proven`: "working or blocked, with a PR, and at their
pushed head a VERIFIED verdict ... and the Inspector's approval since their last round. CI is not
read." So the CR above also starts with a green CI below, during the closing or while the one below
is blocked (`verify.md` C10: offered after `handback blocked question`). The source,
`investigator/investigation.md` R6, says when the state "verified with CI red or unread" exists,
not when the start fires.

Replace with: "The chained start waits for no CI, but a Driver reads CI before the verification:
it gets ahead of a green CI only where CI turns red or is unread after a verdict (a re-run, a
carried verdict); otherwise it saves the closing, or the time the one below stays blocked."

F2. Human decisions. `02-answers.md`, "Confirmed by the user": six behaviour choices, answered
"Oui a tout". The section has the rounds, decide-alone and never-stop decisions only. Missing: the
20 minutes, the repair change at the bottom of the stack and started, the chained start without CI,
and questions in text. Deliverables states the behaviour, not that the user decided it.

Add the bullet: "Confirmed by the user: the Site Manager counts as blocked after 20 minutes with no
answer; the repair change for a shared red check goes at the bottom of the stack and is started; a
chained change does not wait for the CI below; questions during a batch are asked in text."

## Wording

Wording: Deliverables: "the Foreman asks for one repair change (`order add --repair`) and" -> "the Foreman asks the Site Manager for one repair change (its yes is `order add --repair`) and"
Wording: Deliverables: "" -> "- The Site Manager restarts a Chantier Board that is down, as it listened, and says so."

## Passed, with proof (all at 9266ed6)

- Rendering: `gh api repos/gsemet/chantier/pulls/771` with `Accept: application/vnd.github.full+json`:
  sections, lists, the `Details` fold, six task boxes and six `img` elements render.
- Images: the six attachments answer 200 `image/png`; each `sha256sum` equals the file of
  `verifier/evidence/before|after/` in the same place of its pair. These six were opened in the full
  pass (`verify.md`, "Seen on the Board and the diagrams": change visible, no user name, no home
  folder); unchanged, not reopened. They sit in Deliverables, captioned `4b79d1d` / `9266ed6`, as
  `.agents/guidelines/screenshots.guidelines.md` asks.
- Summary, Deliverables: `verify.md` C1-C13, C-autonomy, M1-M7.
- Autonomous decisions: `commands/orders_own.py` (`_check_asked`: the ask's folder must be the
  added one; `_check_slots`), `core/heads.py` (`approved_and_verified`), `stacks.py` diff
  (`under = [x for x in order[:i] if x.stacked or x.pr or x.kind == "release"]`).
- Known gaps 1: `_check_asked` looks for no answer and no budget; `check_budget` is in
  `rails.check_take` (line 351) and not on the add path; `topics/repair-cr.md` step 4.
- Known gaps 2: `verify.md` M5.
- Known gaps 3: opened `docs/board-mod-batch.png`: `working Round 1/3`.
- Known gaps 5: `board/command.py:224` removes the `board.json` server entry on a clean stop.
- Known gaps 6, 7, 8: `verify.md`, "Seen, not a failed claim".
- Changes: the named files are in `git diff --stat origin/main...HEAD`; word counts `verify.md` C14.
- Impacts: `verify.md` C1, "Seen on the Board".
- Test box 1, new or changed tests fail on the previous code: no proof was recorded before this
  pass; recorded now in `verifier/evidence/tests-on-base.txt`. The head's tests over the source of
  4b79d1d (`git archive`, pytest `pythonpath`; probe tree then deleted): own orders, round matrix,
  rail refusals, takeable grounds, ready line: `24 failed, 95 passed`; `test_order_after.py`:
  `ImportError: cannot import name 'rails_proven'`.
- Test box 2: `gates/20261231-173902.log`, `result: pass at 9266ed6...` (`verify.md` C16).
- Test box 3: `verify.md` C-claims and M1-M7 at 9266ed6; `verifier/evidence/before-after.md`.
- Test box 4: `log CR-707`: `r4 inspector approved at 737a16f`, `r4 approved at 737a16f, committed as
  9266ed68`.
- Test box 5: `log CR-707`: `verdict result=VERIFIED head=9266ed68...` (before this pass).
- Test box 6: `gh pr checks 771`: the six jobs `pass`, `headRefOid` 9266ed68...
- No `STALE` mark, no `UNVERIFIED` claim, no `issue:` line, head unmoved.
