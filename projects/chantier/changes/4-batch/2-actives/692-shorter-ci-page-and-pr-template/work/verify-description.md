# CR-692 description pass (PR 750, as posted)

Result: VERIFIED
Head: 129930463329c37f593bb51de5f1b95b2da1904e
open: none

The full pass's proof stays in `verify.md`. This pass judged the item the last one failed and the lines changed since `work/scratch/pr-body.checked-1.md`, and ran no test.

## Failed item of the last pass

Checked boxes (1299304): HELD. `gh pr view 750 --json body` posts `- [ ] New or changed tests (they fail on the previous code)`, and Known gaps holds `**UNVERIFIED:** the new tests were not run on the previous code to see them fail there.`

## Changed since the last check

Posted text (1299304): `gh pr view 750 --json body` differs from `work/pr-body.md` by one trailing blank line (`diff`: `81d80`).

Render (1299304): `gh api repos/gsemet/chantier/pulls/750` `body_html` holds 10 `h2`, 1 `table`, 1 `details` with its `summary`, 6 checkboxes of which 5 checked, no `img`; the `UNVERIFIED` line and the new Human decisions sentence render.

Wording lines applied (1299304): the `template:` bullet, "Bytes before (`f3b8c68`) and after (`1299304`)", "in CI at `1299304`" and the Human decisions sentence. The base is the one `verify.md` names; the sentence matches `02-answers.md` ("Recommandations des advisors").

CI (1299304): `gh pr checks 750`, all six jobs `pass`, `just scenario (ubuntu-latest)` among them.

Head (1299304): `gh pr view 750 --json headRefOid` (read with the body) and the worktree's `rev-parse HEAD` give 129930463329c37f593bb51de5f1b95b2da1904e; `status --short` is empty.

## Carried

carried from 1299304: the diff against the description, the byte table, the other checked boxes, the gaps and the decisions held in the last pass at this same head, and their lines did not change beyond the above. No image, so no look.
