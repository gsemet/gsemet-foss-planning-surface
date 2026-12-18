# Finish the GFM gaps: version numbers after @, glued tildes, docs

CR-635 (close-the-gfm-gaps, PR 736) merged before two owner answers and the spec critic's first pass reached its specification. They are recorded in the CR-635 folder: `4-batch/3-done/635-close-the-gfm-gaps/02-answers.md` (series 4, answers 7 and 8 and the settled points) and `work/spec-critique-1.md` (11 findings).

What main does not yet do, per those answers:
- Answer 7, "Plus prudent": no e-mail link when a version number follows the `@`: `lodash@4.17.21` (already text), `react@19.0.0-rc` and `pkg@1.x` stay text. Stricter than GitHub; declared as a deviation on the CFM page.
- Answer 8, "Non, garder ces plages": a tilde glued between two characters does not strike: "5~10 and 20~30" stays as written; `~x~` is still struck. A deviation from GFM; declared on the CFM page.
- Settled points: one of the nine disallowed tags inside a removed container goes with its container; one of them directly in a raw `<table>`, outside any cell, shows its text above the table; the inline code shortcut works in a table cell.
- Critic findings 2 to 11 not covered by the merged code (to check one by one against main): docs/user/slash-menu.md line 9, the changelog naming `5~10 and 20~30` and `git@github.com:org/repo.git`, the CFM page's rule on `@` addresses, marker placement and "removed", table alignments matched by rank with a table inside one of the nine tags, evidence covering every relevant CR-623 GFM example.

The owner's order (2026-12-17): fix these in the running batch-15, before the 1.18.0 release.
