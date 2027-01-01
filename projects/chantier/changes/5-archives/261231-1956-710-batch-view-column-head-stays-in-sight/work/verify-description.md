# CR-710 verification, PR description pass 2
Result: VERIFIED
Head: c769efcb8a0a0caffe1a27f4fabcb3b2d32be87e
open: none

## Judged text

Posted body of https://github.com/gsemet/chantier/pull/772 (`gh pr view 772`), `headRefOid` `c769efcb8a0a0caffe1a27f4fabcb3b2d32be87e`; `diff` with `work/pr-body.md`: one final newline only. Judged: the two items failed by pass 1 and what changed since its copy (`git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`): those two only.

## Items

D1 VERIFIED c769efc. "No column head on a wide window, where the page does not scroll." is now the first line of "Autonomous decisions" and gone from "Human decisions", which keeps the user's one (the whole top block stays). Source: `02-answers.md` line 12, "settled by the Site Manager". Both sections render.

D2 VERIFIED c769efc. Posted: "At 900x400 the legend tooltip reaches under the bottom bar; scrolling the page shows its lower part." Proof, carried from c769efc (pass 1, same head): `desc_size.log` (`window 400, tip 320, top 109, barTop 327`) and `desc_tip.log` (last line hidden at scroll 0, seen from scroll 120).

The other items: carried from c769efc: pass 1 found no fault, and their text is unchanged.

## For the Driver

"Local gates at `c769efc`: None" still holds: the `just scenario` gate at this head (`work/gates/20261231-200514.log`) was still writing at 19:11:32Z, with no final result. Once it ends, that line has to say its result.
