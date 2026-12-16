# Before and after

Before: base 11ba1666 (the stack's base, CR-637's head). After: pushed head 26320f66452ab79862dc432e7a0316a254acbf22 (26320f6).
Taken by `scripts/docs_screenshots.py --out <dir> --checkout <folder> --views batch,project,config-limits` (laptop 1400x860, clock fixed
by the script) on the fictional demo of each revision, each taken from `git archive` of the revision (no worktree), with two edits of the demo
data so the surface limit shows: `docs/demo/chantier.yaml` = `surface:\n  slots: 2` (the demo has one running batch with 2 Drivers), and CR-147's
`after` emptied (batch.json and depends.json) so that the next CR is ready and only the surface holds it back. Same edit on both sides.

| Pair | What it shows | Before (11ba166) | After (26320f6) |
| --- | --- | --- | --- |
| Batch head | the Slots card gains "Surface 2 of 2" and the reason sentence; the head chip "Surface 2 of 2"; the CR-147 card shows "slots held back: ..." | before/batch-pc.png | after/batch-pc.png |
| Home card (the project's Home, batch card) | the Slots figure gains "Surface 2 of 2" and the reason sentence | before/project-pc.png | after/project-pc.png |
| Configuration, Limits tab | the new group "The whole surface" (surface.slots = 2, surface.reservation inherited 3m), saved in the surface's own file | before/config-limits-pc.png | after/config-limits-pc.png |

Notes
- The before of the Configuration page shows the base's own red line `unknown key "surface"` because the shared demo chantier.yaml holds the key the base does not know: that is the base's real answer to the key.
- Phone captures (375x812) were taken and not kept: their first screen does not show the changed parts (the batch card and the surface group sit below the fold, the batch head's figure wraps), so they prove nothing the laptop pair does not.
- The demo has one running batch, so "Surface 2 of 2" has no other project; the multi-project figures are proved on the CLI (cli-run.log) and the board's data (cli-board.log).
- Look: each kept image was opened; only made-up paths (/home/demo/...) show; no user name or home folder. Not uploaded by the Verifier: the Driver uploads them.
