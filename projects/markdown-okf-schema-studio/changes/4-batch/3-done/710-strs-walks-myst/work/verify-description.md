# Verify CR-710, description pass: VERIFIED
Head: 31a7bcad9e40ba7fb5b510ca72411588bcc0c6d2

The one failed item, "Description: known gaps", is fixed in the body as posted on PR 848.
open: none

## Description: known gaps

Judged at 31a7bca, body as posted (`gh pr view 848 --json body`, kept in `scratch/pr-body.posted-3.md`; `git diff --no-index --ignore-space-at-eol --ignore-blank-lines` against `work/pr-body.md`: exit 0, no difference).

`grep -nE "^- (As on the base branch|Context tags around a card)|card that holds an alert"` on the posted body, two hits:
- line 182, "As on the base branch: ...": the card-with-alert sentence is gone; its five remaining gaps are those proven before (carried from 31a7bca: same head, same output on head and base in `probe3-{head,base}.log`).
- line 183, a bullet of its own: "Context tags around a card that holds an alert show the card as an unresolved directive, with the alert's source and a stray `:::` block; the base branch showed neither the card nor the alert there."

`node --import ./scripts/register-myst-patches.mjs <work>/scratch/verifier-ci/probe6.js <worktree> head|base`, run again at 31a7bca, 6 pass and 0 fail on each, case `tags-around-card`:
```
head: text "<task>\n\n{card} Title\n\n````{note}\n:class: simple\nZZINSIDE\n````\n:::\n\nLater heading..."  unresolved 1, alert source shown
base: text ":::\n\n\n</task>\n\nLater heading..."                                                      unresolved 0, neither card title nor alert text
```
Both halves of the new bullet hold.

The other items of the earlier passes are carried from 31a7bca: same head, not in this pass's scope.
