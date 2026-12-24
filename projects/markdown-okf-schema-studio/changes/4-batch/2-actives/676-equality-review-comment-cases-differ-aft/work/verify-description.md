# CR-676 description check, PR 799

Result: VERIFIED (short pass 2: D1 and the two Wording lines of pass 1).
Head: 11fe5be6a81bcaedbd7ea126f61e9a3a1c5dc7ae
open: none

## D1 VERIFIED (11fe5be): the accepted limit is listed

- `gh pr view 799 --json body,title,headRefOid,baseRefName,isDraft`: head 11fe5be, base main; "Autonomous decisions" now holds "The limit given first under Known gaps (bars out of view after a scroll of less than one viewport with edit mode on) is accepted and not fixed here."
- It matches `02-answers.md` ("The limit (bars out of view after a short scroll) is accepted", Chief of Staff) and the first bullet of "Known gaps".

## W1 VERIFIED (11fe5be): Known gaps, coloured code spans

- Posted as proposed. Base: `work/coder/r1.md`, "Intermittent failures" (1 failing run of 6 on base, `work/gates/base-link-definition-*.log`).
- Code block without its colour: `work/gates/just-check-run2-unit.log` lines 8808-8816, "label Python colours the string", actual `<pre><code class="shiki language-Python">x = "a"\n</code></pre>`.

## W2 VERIFIED (11fe5be): Test plan, checks before the commit

- Posted as proposed. `work/gates/head-ci-equality-4-run2.log` ends "ci-equality: passed" (11:42), `requirements-lint.log` "0 errors" (10:44), both before commit 11fe5be (14:04), whose parent is 2ad9205 (`git log -2`).

## The change since pass 1, and what is carried (11fe5be)

- `diff work/scratch/pr-body.checked-1.md work/pr-body.md`: three lines only (the new bullet, W1, W2). No other text moved.
- Posted body against `work/pr-body.md`: `diff` shows only one added final newline.
- `gh pr checks 799`: every run check passes, the others are skipping.
- Carried from 11fe5be6: rendering, diff coverage, figures, checked boxes, gaps and references (pass 1; same head, unchanged text).
