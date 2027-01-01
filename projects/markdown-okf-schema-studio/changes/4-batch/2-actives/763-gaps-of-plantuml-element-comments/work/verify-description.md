# Description check of PR #936 (CR-763)

Result: VERIFIED
Head: 95112cbfa2205510468e55b3f23ca4c5fb712524
open: none

## This pass: the failed item and what changed since `scratch/pr-body.checked-1.md`

- Impacts (project rule), now met: the two lead sentences and their four images follow the two bullets of `## Impacts`; Deliverables keeps the flowchart and the table. Proof: `git diff --no-index scratch/pr-body.checked-1.md pr-body.md` shows that move, byte for byte the same lines and image URLs.
- New `## Autonomous decisions` section (the same diff; nothing else changed): it agrees with the first Known gaps bullet and invents no behaviour.
- Posted text: `gh pr view 936 --json body` against `pr-body.md` with `git diff --no-index --ignore-space-at-eol --ignore-blank-lines` gives no difference; `pr-body-posted.md` differs only by one trailing blank line.
- Head: `git rev-parse HEAD` and the PR's `headRefOid` are 95112cbfa2205510468e55b3f23ca4c5fb712524; `git status --short` is empty.

## Carried

- Facts, render, diff against the body, test plan boxes, Review box and `issue:` line: carried from 95112cb (previous description pass): same head, text unchanged apart from the two edits above.
- Images: carried from 95112cb: the same four attachment URLs, look passed, not opened again.
