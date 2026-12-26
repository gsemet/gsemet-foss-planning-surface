# CR-696 description pass: NOT VERIFIED
Head: 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0
Result: NOT VERIFIED. The posted body of PR 837 states the search rule wrongly in Deliverables.
Failed: D1, the search diagram: with several arrows matching by ends, it looks among all arrows; the code does not.
Failed: D2, "For an arrow, the search by text applies only when its text carries a label": false for parallel arrows.
open: D1, D2
Wording: 4, listed at the end.

## Basis

- Read from the forge: `gh pr view 837 --json body,headRefOid,...`: head `9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0`,
  draft, base `main`. `diff --strip-trailing-cr` against `work/pr-body.md`: one trailing blank line only.
- `git status --short` in the worktree: empty. Probes are in `work/scratch/verifier/`; `<tree>` is the worktree.

## Failed claims (judged at 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0)

D1: NOT VERIFIED. Posted: "stored id or ends match one element?" then "no" leads to "same text among elements of the
kind?", and "one or more" leads to found. "No" includes "several". `findDiagramTarget` then searches only the arrows
that matched (`else if (named.length > 1) found = withText(named);`), as CFM 0.2 step 2 says.
`node search-rule.cjs <tree>`, two arrows A to B without the stored text and an arrow C to D with it:
`parallel, text changed, same text elsewhere -> NOT FOUND`. The posted diagram says found.

D2: NOT VERIFIED. Posted: "For an arrow, the search by text applies only when its text carries a label." The label
condition holds only when the id or ends match nothing. Same probe, two arrows A to B without a label:
`parallel, no label, told apart by text -> A to B "-.->" line 4`.

Replacement for the diagram and the sentence under it (drawn by the locked Mermaid, `node body-mermaid.cjs <tree>`
on this file):

```mermaid
flowchart TD
  A{elements with the<br>stored id or ends?} -->|one| F[found]
  A -->|several| B{those with the<br>stored text?}
  A -->|none| C{same text among<br>elements of the kind?}
  B -->|one or more| P[nearest to the stored position] --> F
  C -->|one or more| P
  B -->|none| N[Target not found]
  C -->|none| N
```

"When the id or ends match nothing, an arrow is looked for by its text only when that text carries a label."

## Passed (all at 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0)

- Renders: `gh api .../pulls/837 -H "Accept: application/vnd.github.html+json"`: every section, both tables, the
  code block, the task list and seven `<img>`. The posted Mermaid draws: `drawn {"nodes":5,"edges":5}`.
- Links: seven `curl` downloads, each `200 image/png`; each file's `git hash-object` equals the blob of the same name
  in `git ls-tree 7a9bc165...` and in `work/verifier/evidence/`. `git ls-remote`: `7a9bc165...` is the head of
  `chantier/batch-16/cr-696-read-and-show-a-comment-on-an-element-of-assets`.
- Captions: before light and dark show the four threads orphaned; after shows box, arrow and subgraph highlighted and
  one badge; "Highlighted box" shows the box's thread open; "Deleted element" shows "Target not found"; example 26
  shows "Review" highlighted with Ada's thread open.
- "Older versions list such a thread as orphaned and never rewrite it" (and the same in Blast radius): orphaned in
  the before images; `git show ede76b78:src/core/comments/inFileThreads.ts`: `editableThread` refuses a thread whose
  reason is "the thread block is not valid".
- "They fail on the previous code": `git cat-file -e ede76b78:<file>`: `diagramTarget.ts`, `flowchartSource.ts`,
  `diagramElements.ts`, `diagramOverlay.ts` absent; the new test files import the first two or assert the new
  highlight and "Target not found", which the base lacks (it lists every such thread as not valid). Read from the
  imports, not run on the base.
- Other boxes: requirements (`verify.md` C23; `work/coder/r2.md`: `just requirements-update` exit 0); changelog (one
  line added under `## Unreleased`); local gates (`verify.md` C18); review (`chantier log CR-696`:
  `move c4d3476..9160101 (clean) inspector approved at 9160101c...`); CI (`statusCheckRollup`: every run success or
  skipped).
- Other statements match `verify.md` (C1, C4, C8, C9, C12, C16, C21, C22, C24) and the diff; `package.json` changes
  only `test:breakout`, so no new dependency. Human decisions match answers 10, 12, 13, 21, 22, 23, 26 and diagram-comments-Q3 of
  `02-answers.md`. No `issue:` line (origin: verbal). No `STALE` mark, no `UNVERIFIED` claim.

## The look

Opened: the seven images as downloaded from the posted links. None shows a user name or a home folder.

## Wording

Wording: Test plan: "Local gates: `just check` passed at 9160101 (carried from c4d3476)" -> "Local gates: `just check` passed at c4d3476, carried to 9160101 (same patch, rebased on a newer `main`)"
Wording: Impacts: "Compared with the design mock:" -> "Compared with the design sketch made before this change (not in the repository):"
Wording: Changes: "" -> "- The user documentation of review comments, the writing skill and the glossary describe the diagram target. The security scan tests move to `test_security_scan_summary.py`, to keep `test_workflows.py` under the file size limit."
Wording: Human decisions: "Boxes, arrows and subgraphs; one element per thread." -> "Boxes, arrows and subgraphs, words that CFM keeps for every diagram type; one element per thread."
