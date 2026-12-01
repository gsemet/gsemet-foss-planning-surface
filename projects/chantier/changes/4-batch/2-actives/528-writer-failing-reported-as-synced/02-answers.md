# Answer 1 (the owner, 2026-12-01, in chat: "On grille tout ça et on empile pour cette nuit")

Grilled in the night's lot, with the Chief of Staff's restatement, no objection raised: a writer that fails is reported as failing by `sync`, `status` and `preflight`, with since when and the last error; nothing says "synced" while changes stay unpublished; the CR also looks for the cause of the 2026-11-27 failure (38 cycles with `is not inside a git repository`, the old board process suspected, not proved).

# Answer 2, writer-Q1 (2026-12-01, the owner)

Preflight: A (recommended). P13 goes red when the writer fails, so a batch does not start with a failing writer; `status` and `sync` show it too.

Destination: running batch batch-33.

# Answer, defaults for the night (2026-12-01)

Chief of Staff's cautious defaults for the specification, on the owner's word « Stop les questions » (2026-12-01), from an advisor (Fable) that read the code at 5776b305; an open point takes the default, noted in the spec as taken for the owner. General rules for the batch's stack: a card sentence only where an old one becomes false; an AGENTS.md edit only where a rule becomes false; tests parametrized in existing files (the 30 s allowance of `just test`); a cause that stays unfound after a time-boxed look is said in Known gaps, and the rest ships.

Defaults: no new state unless needed. After 2 failed cycles in a row the writer line says `failing since HH:MM: <last error>`, and "synced" never prints while paths are pending. P13 goes red (it is a warning today). The cause of 2026-11-27 stays unfound: say so in Known gaps and ship. No automatic restart of the board.

# Answers to the spec-writer's five questions (2026-12-01, the Chief of Staff, cautious defaults for the owner)

1. A cycle that raised before reading the changes: `blocked` at once.
2. P13 goes red for `blocked` and `stopped` only.
3. The forge hub's stale read of 08:26: a separate CR (`forge-hub-missed-a-merge-the-watcher-nev` is in the same batch); not here.
4. A hung writer, `last_cycle` stale with the state unchanged: not here; Known gaps.
5. If the cause stays unproved, `Repo._external`'s refusal may carry git's own stderr, in the message only, with no change of behaviour.

# Spec critic: two questions answered, five fixes to apply (2026-12-01, the Chief of Staff, cautious defaults for the owner)

Answers (the critic's recommended ones):
- Q1, `since`: from the first failing cycle of the episode, kept across cycles and across the `syncing` steps between them. One field in `failure` holds it.
- Q2, who is told when the project list cannot be built: the projects of the last good cycle; with none, no journal line. The `writer:` line and P13 still show the failure, and the spec says so.

Fixes the writer applies, once:
- A raise after the reads (an `OSError` in `_commit` or `_integrate`): say the rule (handled like a failed git step, `pending` first, `blocked` at the second cycle, told apart by `self.step`), and add it to test 1's parametrization.
- Keep `since` out of STATUS.json (the `writer:` line already carries it): no change to `types/` or `hooks/`, no `just mod`, no pane screenshot.
- The line's shape that the tests pin: `blocked (git-error) since HH:MM, N cycles: <last error>`. For a raise before the reads, "at once" replaces the night default's "after 2 cycles". The `failing since HH:MM: <last error>` shape is not used.
- The cycle count is printed only when the reason is `git-error` or `path-too-long`. A cycle that does not complete (early return, conflict branch) does not end the episode; only `_finish` clears `failure` and tells `sync-resumed@1`. Add this to test 2.
- Test 5: the candidate "stale environment of the old process" counts as reproduced only if `git rev-parse` answers empty with a non-zero exit in a folder that is inside a repository; otherwise it is ruled out, and the claim about the old process stays unproved.
- Say when each journal line is flushed (a `sync-blocked@1` from `note_error` is flushed at the next cycle's end), in test 2.
