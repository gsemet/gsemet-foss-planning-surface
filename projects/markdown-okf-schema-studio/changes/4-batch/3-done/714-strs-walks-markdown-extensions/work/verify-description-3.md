# CR-714 description pass 3 (PR 852)

Result: VERIFIED (the changed Test plan lines and the new Known gap hold)
Head: 7f437c17c60ebf99e5430b9cfe04c77fce412e35
Posted body = work/pr-body.md = work/scratch/pr-body.checked-3.md
open: none
Wording: 2 (below)

## Judged at 7f437c17

Posted text: `gh pr view 852 --json headRefOid,baseRefName,isDraft,body` (work/scratch/pr852-3.json): head 7f437c17, base main (db8e520), draft, mergeable; body equal to both local copies (line ends and trailing blanks aside).
Rendering: `gh api .../pulls/852` body_html (work/scratch/pr852-3.html): 10 headings, 3 tables, 1 fold, 10 of 10 boxes checked, no image, so no image look. No user name, "Users" or STALE in the text (0 hits).
Changed since pass 2: `git diff --no-index pr-body.checked-2.md pr-body.md`: five Test plan lines and one Known gap. Everything else is carried from pass 2 (fbb2a7e): same text, and `git range-diff ef8600c..6e1d577 db8e520..7f437c17` shows the CR's own added and removed lines kept (context only differs).

- Real VS Code line: PASS. `gh run view 52287026757`: success, workflow_dispatch, head 6e1d577; jobs and steps: verify.md C8. Screenshot at fbb2a7e (run 52267279861: success, head fbb2a7e): verify.md C9.
- Walks in CI line: PASS. `gh run view 52303470047`: success, head 7f437c17; 159 pass, 0 skipped, 0.87 s and 0.38 s: verify.md C3; 379 s against 400 s on main at db8e520: C16.
- Local gates line: PASS. `just check` and `just unit`: the Driver's note at 4d591a0 (same files as fbb2a7e, pass 1). `just ci-viewer-graph` at 6e1d577: CR log note of 11:34Z, work/ci-viewer-graph-rebased.log (60 pass, 0 fail, "ci-viewer-graph: passed"). `just integration`: unchanged, pass 1.
- Review line: PASS. CR log: "move 6e1d577..2d75031 (conflict) inspector approved at 2d75031" (and fbb2a7e..6e1d577 at 6e1d577). `git rev-parse <sha>^{tree}`: 2d75031 and 7f437c17 are both 1db494b3, so the approval carries. (verify-delta.md's "one blank line later" is inexact: the blank-line commit is already in 2d75031.)
- CI green line: PASS. `gh pr checks 852`: every check pass or skipping.
- Known gap: PASS. `gh run list --branch <CR branch>`: the last real VS Code run is 52287026757 at 6e1d577. `git diff --stat ef8600c db8e5200 -- src/`: 24 files. They run on push to main: AGENTS.md "Main targets".
- Grep line (unchanged, re-run because the head moved): the posted `grep -nE` over the walk, the reading and gfm.acceptance.ts at 7f437c17: one hit, `__dirname`.

## Wording

Wording: Test plan: "Local gates: at fbb2a7e, before the later rebases," -> "Local gates: at fbb2a7e (carried from 4d591a0: same files), before the later rebases,"
Wording: Test plan: "Review: approved; carried to 7f437c1 across rebases (same own changes, plus one blank line in the requirements log, also reviewed)." -> "Review: approved at 2d75031, carried to 7f437c1 (same files)."
