# CR-723 description pass 2 (PR 866, as posted)

Result: VERIFIED. The one failed item of pass 1 (D1) is met and its Wording line is applied.
Head: 4a0406b66b98317f2b1cbb25eaa05bb3b0a031da
open: none
Scope: D1, the Wording line, and the diff of `scratch/pr-body.checked-1.md` against `pr-body.md`.

## Judged (4a0406b)

D1: met. 4a0406b.
`gh pr view 866 --repo gsemet/markdown-okf-schema-studio --json title,body,headRefOid,isDraft` (head
`4a0406b66b98317f2b1cbb25eaa05bb3b0a031da`, same as `git rev-parse HEAD` in the worktree): Impacts now holds its
former text, the sentence "Replace all by the same text, from "2 of 3", before (68d0e10) and after (4a0406b), ...
Chromium:" and the two images. Deliverables keeps the lead sentence of the table, the table and the reader's-move line.

Wording of pass 1: applied. 4a0406b. The same body says "in the embedded Studio (the Studio packed for web
applications) in a headless Chromium".

Change since the last check: met. 4a0406b. `git diff --no-index scratch/pr-body.checked-1.md pr-body.md`: only that
move, that wording, the two image paths replaced by attachment URLs, and a trailing newline.

Renders: met. 4a0406b. `gh api -H "Accept: application/vnd.github.html+json"
repos/gsemet/markdown-okf-schema-studio/pulls/866 --jq .body_html`: seven sections, the table, two `img` elements
under Impacts, six checked boxes; no fold, no empty section.

Images: met. 4a0406b. `curl -sSL` of both attachment URLs (into `scratch/desc-pass-2-images/`): 200, `image/png`,
17192 and 17124 bytes. `sha256sum`: before 95f93fd9..., after 6db6fe27..., each equal to its file in
`verifier/evidence/`. Look carried from 4a0406b (full pass): same bytes, no username or home folder.

CI box: met. 4a0406b. `gh pr view 866 --json statusCheckRollup`: 18 SUCCESS, 10 SKIPPED, nothing else.

## Carried

carried from 4a0406b: the head has not moved and the text of these items is unchanged (the diff above): match with
the diff, stated facts, the other checked boxes, Review box, gaps and decisions (pass 1, "Checked and met").
