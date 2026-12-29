# CR-737 description pass 2, PR 890 as posted

Result: VERIFIED. The two failed items (D1, D2) and the two wording lines are fixed; nothing else changed.
Head: a847d01aa4f81b8ac8c434e57024dda4202b48e7
open: none
Wording: 0

## Failed items, judged again (at a847d01)

D1. Holds. `gh pr view 890 --json body,title,headRefOid`, Summary: "a right-to-left item had its text on the right but its bullet or number on the left, far from the text; its checkbox or radio control touched the text, outside the right edge of the column."
Proof: `verifier/probe-out/before.json`, `lists-900` (base 2308f56): the two Arabic controls are at x=783.3 to 796.7 and 783.6 to 797.6, starting where their text ends (783.3, 783.6), past the item edge (778).

D2. Holds. Posted row: "Code block, table, formula, note or picture inside a right-to-left item | Left to right, except when a block of the item, such as a code comment, gave the whole item its right-to-left direction: then code punctuation moved and table columns were swapped | Left to right".
Proof: `before.json`, `blocks-900`: the item is `rtl` on base; its code block starts with an Arabic comment (`verifier/probe.test.cjs`, `BLOCKS`); `verify.md` ("Added behaviours", a847d01) records `;print("hello")` and swapped columns on base, left to right after. The row now agrees with the posted `before-blocks-900.png` and `after-blocks-900.png`.

## What changed

- `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: the Summary sentence, that table row, and two Test plan bullets ("at a847d01; they fail on the code of 2308f56"; "software requirements updated"). Both wording lines are applied.
- `gh pr view 890 --json body --jq .body | diff --strip-trailing-cr -B - work/pr-body.md`: no difference.
- Renders: `gh api .../pulls/890` (full+json), `body_html`: the new Summary paragraph and table row are there, the row in its three cells.
- Head: `gh pr view` and `git rev-parse HEAD` in the worktree both give a847d01aa4f81b8ac8c434e57024dda4202b48e7.

## Carried

carried from a847d01: same head, text and picture links unchanged (pass 1): pictures, look, diff coverage, test plan proofs, autonomous decisions, gaps, internal references. No image opened again.
