# CR-696 description pass: VERIFIED
Head: 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0
Result: VERIFIED. D1 and D2 are fixed, the four wording changes are posted, the new diagram draws.
open: none

## Basis

- Second pass, on the failed items only. Judged at 9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0.
- `gh pr view 837 --json body,headRefOid,...`: head `9160101c1ecfad3f5ec66bcd55cc1876ab0a0fc0`, the worktree's
  `git rev-parse HEAD`; draft, base `main`.
- `diff --strip-trailing-cr work/scratch/verifier/posted-body-2.md work/pr-body.md`: one trailing blank line only.
- `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: the diagram, the sentence under it and the
  four wording lines; nothing else changed.

## Claims

D1: VERIFIED. The posted diagram sends several arrows matching by id or ends to "those with the stored text?", and
none of those to "Target not found". `src/core/comments/diagramTarget.ts` lines 122-129 does the same.
`node search-rule.cjs <tree>`: `parallel, text changed, same text elsewhere -> NOT FOUND`, as the diagram now says.

D2: VERIFIED. Posted: "When the id or ends match nothing, an arrow is looked for by its text only when that text
carries a label." Line 129 applies `linkHasLabel` only when nothing matched by id or ends. Same probe:
`parallel, no label, told apart by text -> A to B "-.->" line 4`, the diagram's "several" branch.

Diagram: VERIFIED. `node body-mermaid.cjs <tree> posted-body-2.md`, locked Mermaid: `drawn {"nodes":6,"edges":8}`, the
six nodes and eight arrows of the source. `gh api .../pulls/837 -H "Accept: application/vnd.github.html+json"`: a
`data-type="mermaid"` section holding that source, then the sentence.

Wording: VERIFIED, the four changes are in the posted body: "Local gates: `just check` passed at c4d3476, carried to
9160101 (...)"; "Compared with the design sketch made before this change (not in the repository):"; the Changes bullet
on documentation and `test_security_scan_summary.py`; "words that CFM keeps for every diagram type".

## Carried

Every other item of the first pass: carried from 9160101 (same head; the body diff above leaves them unchanged).
The images were not opened again: their links are unchanged.
