# T3 Code leaves no merged worktree; a repeated merge records nothing

On T3 Code the merged CRs' worktrees and branches are still kept at the pause. In run 7 `order merged` kept all five because each record "still holds its Driver" (a T3 delegated task), although every Driver had handed back before the merge; `close` listed them and the operator removed them by hand (finding 4, rail J14, audit FAIL; run 6 failed J14 too, and CR-561 was meant to fix it). Also: after the batch had paused, a second `order merged` for the 5 CRs printed "already merged", exited 0 and still added an order each (O-6 to O-10, finding 10).

Fix: a merged CR whose Driver has handed back leaves no worktree or branch at the end of the batch on T3 Code (find first why CR-561's change did not apply: read the run's record); a repeated `order merged` records nothing.

Source: eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, chantier at 36f7d4b), report `evals/results/real-foreman-2026-12-03-run7.md` (PR #552; copy in `C:/Users/gaeta/Projets/chantier/.claude/worktrees/eval-real-foreman-run7-report/evals/results/`). Run record: `C:/Users/gaeta/Projets/chantier-eval/real-foreman-2026-12-03-run7/.agents/changes/5-archives/batches/`.
