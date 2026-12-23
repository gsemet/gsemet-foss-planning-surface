# CR-663 description pass, short (PR 703 as posted)

Result: VERIFIED
Head: 0a63aabfeda52df831fc85e6539c2b6c85307ae9
open: none
Scope: the item the last pass failed and the lines applied from its Wording. CI box unchecked, not
waited for. The rest is carried from the last pass at 0a63aab: the head has not moved and those
lines did not change.

## 1. "Known gaps": the "stacked on" phrase is gone

SHA 0a63aabfeda52df831fc85e6539c2b6c85307ae9.

- Posted line: "The scenario runs in CI on Linux only; no local Windows run was made for this PR."
- `gh pr list --state all --base <this PR's branch>` -> `[]`: no PR is stacked on it.
- `chantier log CR-663`: no gate entry, and `ship` still says no long gate passed at 0a63aab.

## 2. Posted body, head, rendering

SHA 0a63aab.

- `gh api repos/gsemet/chantier/pulls/703 --jq .body` against `work/pr-body.md`: equal but for one
  trailing newline of the output; head 0a63aab, open, base CR-661's branch; worktree HEAD the same,
  clean.
- `body_html` (full+json): the new lines render as written (paragraphs, code spans, task list);
  "CI green at `0a63aab`" is the only unchecked box.
- `git diff --no-index pr-body.checked-1.md pr-body.md`: the changes are the failed line, Blast
  radius, the Evidence and Verified lines, and the new Impacts paragraph.

## 3. The applied lines have their proof

SHA 0a63aab; the runs are `verify.md`'s at 3def993, carried: clean rebase (`range-diff` `=`, last
pass; log `carry`, `verdict_from=3def993`).

- Blast radius: the card's rule is `verify.md` claim 9.
- Impacts, dry run under PowerShell and `sh`: claim 2. Invalid notes stop before `lint`: claim 3.
  Killed during `test` leaves tree and version unchanged, base left the version files bumped:
  claim 3 and `verifier/evidence/before-after.md`.
- Evidence and Verified boxes: "carried from `3def993`: clean rebase" gives the SHA and reason.
