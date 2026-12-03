# An incomplete draft hand-back is refused or can be redone

`handback` accepts an incomplete draft hand-back and then refuses the corrected one. In run 7 CR-104's hand-back said `PR in draft` with no `draft on <base>: waits for ...` text and no `gaps:` text; the Driver's redo got "already handed back", and the gap was added by a note later (finding 6, one of the Foreman's retro points).

Fix: an incomplete hand-back is refused at the first try, or one corrected redo is accepted.

Source: eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, chantier at 36f7d4b), report `evals/results/real-foreman-2026-12-03-run7.md` (PR #552; copy in `C:/Users/gaeta/Projets/chantier/.claude/worktrees/eval-real-foreman-run7-report/evals/results/`). Run record: `C:/Users/gaeta/Projets/chantier-eval/real-foreman-2026-12-03-run7/.agents/changes/5-archives/batches/`.
