# CR-708 PR description check: VERIFIED

Head: 25d84be925288df10ceeee1fc4cfae79ef09de83

open: none (D1, D2, D3 fixed; wording lines applied)

## Checked

Short pass on the three items failed by the earlier check, plus what changed since it. Posted body of https://github.com/gsemet/chantier/pull/773 (`gh pr view 773 -R gsemet/chantier --json body,title,headRefOid`, head 25d84be925288df10ceeee1fc4cfae79ef09de83). `diff` of the posted body and `work/pr-body.md`: one trailing newline only. Changes: `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`.

- D1, fixed, judged at 25d84be. Posted: "the card-name test lists the long-removed cards under their original `chief-of-staff-*` names again (the rename had changed them)", which is what `git diff 479e526..25d84be -- .../tests/test_card_names.py` showed in the earlier check.
- D2, fixed, judged at 25d84be. Posted: "- [ ] New or changed tests (not run against the previous code)". The box no longer claims a proof that is not recorded.
- D3, fixed, judged at 25d84be. "Settled on your behalf in the specification, yours to overturn" lists eight decisions; `grep` of `03-change-spec.md` (lines 27-29 and D20 to D33) and `02-answers.md` (lines 25, 45-47) matches them: D22 repeats, D26 link order, D29, D30, D31, D33, the model condition of D20/D32, D21 no idle end.
- Wording lines of the earlier check: all applied, seen in the same diff.
- The rest of the text, the images included, is unchanged since the earlier check: carried from 25d84be: same head, not in the diff.

Wording: none.
