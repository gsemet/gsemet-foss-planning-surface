# T3 Code prices the batch, and close refuses an unknown final cost

On T3 Code a batch run by a Foreman can end with no cost at all. In run 7 `cost --explain` and `cost --by cr` failed with "no priced calls in the Foreman transcripts: the Foreman's thread: not in T3 Code's store", and two audit checks failed: the Foreman was recorded with its full thread id (`mcp:26517da0-...`) but its transcript as the bare `26517da0-...`, which T3 Code's store does not hold (0 rows; 1 row with the prefix). The Foreman card asks for `foreman transcript <uuid>` (finding 2). `close --yes` then closed the batch with its final cost unknown, although rail C14 says close prices the final cost and is refused when it cannot (finding 3).

Fix: the Foreman's thread is found whatever form of its id the session records, so the run is priced; and `close` behaves as rail C14 says.

Source: eval run 7 (real-foreman, T3 Code, Windows, 2026-12-03, chantier at 36f7d4b), report `evals/results/real-foreman-2026-12-03-run7.md` (PR #552; copy in `C:/Users/gaeta/Projets/chantier/.claude/worktrees/eval-real-foreman-run7-report/evals/results/`). Run record: `C:/Users/gaeta/Projets/chantier-eval/real-foreman-2026-12-03-run7/.agents/changes/5-archives/batches/`.
