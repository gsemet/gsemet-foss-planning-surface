# Description pass CR-707, PR 771: VERIFIED

Result: VERIFIED (short pass on the two failed items and the two Wording lines).
Head: 9266ed68cc5d19af58185f6aa9149bcca5f454b8
open: none

Judged: the body of https://github.com/gsemet/chantier/pull/771 as posted, at 9266ed6, equal to
`pr-body.md` and `scratch/pr-body.checked-2.md` (`diff -B` and `cmp`: no difference). Against
`scratch/pr-body.checked-1.md`, `git diff --no-index` shows only the four changes below.

## F1: Known gaps, chained start. PASS at 9266ed6

As posted: "The chained start waits for no CI, but a Driver reads CI before the verification: ..."
- No CI wait: `rails_proven.proven` asks for working or blocked, a PR, and the verdict and approval
  at the pushed head; its docstring: "CI is not read."
- CI before the verification: `topics/cr-path.md:47` (push, PR, `ship --hold`, CI, the `verifier`);
  `topics/ci-beside-gate.md:6`.
- The time saved while the one below is blocked or closing: `verify.md` C10 (`handback CR-101
  blocked question` -> CR-102 still offered).

## F2: Human decisions, confirmed choices. PASS at 9266ed6

`02-answers.md`, "Confirmed by the user" ("Oui à tout"), six choices: 20 minutes, repair change at
the bottom of the stack and started, chained start, questions in text are in the added bullet;
rounds 4 and 5 and merge/publish/drop/delete are in the first two bullets. Nothing added to them.

## Wording lines, both applied. PASS at 9266ed6

- "asks the Site Manager for one repair change (its yes is `order add --repair`)":
  `topics/repair-cr.md` steps 3 and 4.
- "The Site Manager restarts a Chantier Board that is down, as it listened, and says so.":
  `git diff origin/main...HEAD`, the added line of `site-manager.md`. Card text; the restart itself
  was not run (`verify.md`, as noted there), and the bullet states the rule only.

## Carried from 9266ed6: same head, text of these items unchanged since the first pass

Images (six, in Deliverables), Summary, the rest of Deliverables, Autonomous decisions, the other
Known gaps, Changes, Impacts, Internal references: proof in the first pass of this check.
- Rendering of the changed sections: `gh api repos/gsemet/chantier/pulls/771` (`body_html`): the
  lists render, the new items inside them.
- Head unmoved: `git rev-parse HEAD` 9266ed68..., worktree clean.
- Test plan: `gh pr checks 771`: the six jobs `pass`. The other boxes as proved in the first pass
  (`verifier/evidence/tests-on-base.txt`, `gates/20261231-173902.log`, `log CR-707`).
