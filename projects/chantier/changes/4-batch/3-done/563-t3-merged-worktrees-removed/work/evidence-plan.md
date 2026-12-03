# CR-563 evidence plan

Prove first (spec Q1, Chief of Staff O-146): the spec's claims checked on `origin/main` 0abd6260.

1. The new test in `tests/test_batch_end_routes.py` FAILS before the CLI fix, on the
   repeated-merge assertions only (its cleanup assertions pass). Output kept in
   `evidence/test-before-fix.txt`.
2. The new test PASSES with the fix (`evidence/test-after-fix.txt`).
3. Once, not committed: with the agent-clearing lines of `merge_done` removed, the same test fails
   on the cleanup assertions (`evidence/test-no-clearing.txt`); the lines are put back by an edit.
4. By the real flow, at the pushed head, in a scratch repository of its own: `order merged <cr>`
   twice, with and without `--epoch`, on a running and on a paused batch: second call exits 0,
   prints `<cr> already merged`, no `order O-k:` line, `batch.json` and `events.jsonl`
   byte-identical.
5. `just check` and `just eval-dry-run` at the head; long gate as AGENTS.md says.
