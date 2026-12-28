# CR-700 before and after

Before is the base `3988a0c`, after is the head `2abebe7`.

## The "N files" figure, panel view, laptop

| Before (`3988a0c`) | After (`2abebe7`) |
|---|---|
| ![before 3988a0c](before-panel-pc.png) | ![after 2abebe7](after-panel-pc.png) |

Caption: before `3988a0c`, after `2abebe7`. The same demo, with the same three made-up files under
`work/scratch/` of CR-145 on both sides. The panel head and the card behind it say "12 files" before
and "9 files" after. The file list shows `scratch/notes.txt`, `scratch/probe.py` and
`scratch/run-1.log` on both sides. The `work/` folder heading says 5 on both sides: it counts what it
lists (the PR names this under "Known gaps").

## Reproduce

From this folder's `../probes/shots.py`, once per checkout (the head's worktree, then a detached
worktree at `3988a0c`):

    uv run --script ../probes/shots.py <checkout> <out>

It runs that checkout's `scripts/docs_screenshots.py` (`--views panel,batch-kanban`, clock fixed by
the script), adding to the demo copy of CR-145 the files `work/scratch/notes.txt`, `probe.py` and
`run-1.log`, each holding the line "made-up scratch file". Only the `panel` laptop pair is kept.
