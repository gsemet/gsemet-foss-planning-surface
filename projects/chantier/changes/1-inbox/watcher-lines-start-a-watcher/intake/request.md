# The printed watcher lines start a watcher for each steering session

The watchers do not start as the printed lines say. In run 7 the first watcher ended with "watch: no seat for <project>, so no board started": it ran only after `seat take`, and `open` does not say to take the seat first (finding 8). Then the Foreman's watcher, started from the `watch: not running` line as its card says, ended at once with "the seat of <project> is another session's now; ended": that line is worded for the Chief of Staff (finding 7, one of the Foreman's retro points).

Fix: a session that follows the printed lines and its card ends up with a running watcher, Chief of Staff and Foreman alike, or is told it needs none.

Source: eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, chantier at 36f7d4b), report `evals/results/real-foreman-2026-12-03-run7.md` (PR #552; copy in `C:/Users/gaeta/Projets/chantier/.claude/worktrees/eval-real-foreman-run7-report/evals/results/`). Run record: `C:/Users/gaeta/Projets/chantier-eval/real-foreman-2026-12-03-run7/.agents/changes/5-archives/batches/`.
