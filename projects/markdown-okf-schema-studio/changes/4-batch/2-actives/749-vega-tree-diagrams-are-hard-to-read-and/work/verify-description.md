# CR-749 description pass

Result: VERIFIED
Head: ed5058ef11872112c1cb3961bea1c80fd2d1d601
Base: 515fa1c0037a5f049f0d107667cb4830bf7dfa3e
PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/905 (posted body = work/pr-body.md)
open: none

## Short pass: the failed item and the change

D1: PASS at ed5058e. `gh api repos/gsemet/markdown-okf-schema-studio/pulls/905` (`body_html`): under the `Impacts` heading come the two paragraphs, the sentence "The treemap and tree examples, before and after the change" and the table of four images; `Deliverables` keeps its table and the YAML sketch.

Wording: the six lines of the last pass are in the posted body. `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md` shows them and the D1 move, nothing else.

Posted text: `diff --strip-trailing-cr work/pr-body.md <(gh pr view 905 --json body --jq .body)`: the only difference is one final empty line added by the command.

Renders: same `body_html`: eight headings, both tables, the YAML block, the task list and the four images.

New "carried from a896079" statements: `git rev-parse a896079^{tree} ed5058e^{tree}`: both 5602738f050e2d1856c1ae24c91c4068d28d85c1, so "the rebase left every file unchanged" is true. The pictures are proven at a896079 by `verify.md` C8.

CI box: `gh pr checks 905`: every job that ran passes, the others are skipped.

## Carried from the last pass (same head, ed5058e)

- Head, base and "Stacked on #900"; the diff against the text; decisions; the other proofs of the Test plan: carried from ed5058e: neither the head nor those parts of the text changed.
- Images look: carried from a896079: same four URLs at a fixed commit (0815a73), looked at in `verify.md` (no username, no home folder).
