# CR-689 conflicts (restack on CR-688)
rebase: done, ecf3b0e onto d4fbaed8, new head 2fefcfcba50b24d66bf86d40a58855161b4da159 (one commit), not pushed
gate: `just check-changed chantier/batch-37/cr-688-the-skills-run-the-cli-through-the-launc` passed (1165 passed, 73 of 293 test files; format, lint, mypy, lock, web, release notes ok)
open: none

## CONSTITUTION.md, section `brief` (one hunk, both intents kept)
- base: `brief` records nothing and runs no git write, except a worker's step, note and lease with `--lease <n>`; its other writes are the `newest@1` line and the `work/scratch/` copies.
- CR-689: for the Foreman the printed prompt opens with its numbered first line, and the command reads the seat for it; it still records nothing.
- Choice: the base's text, with CR-689's Foreman sentence before the worker's one. "It still records nothing" is dropped: the sentence just before already says so.

## skills/chantier/roles.yaml, foreman `commands` (one hunk)
- base added `environments`, CR-689 added `brief`. Choice: both.

## commands/brief.py (two hunks)
- Module docstring: CR-689's reads (the Foreman's review steps and seat) with the base's exception for a worker's `--lease`. The CR's "renews no lease, appends no journal line" is dropped: untrue with that exception.
- Imports: the base's `take_stack.stack_block`, `observation` and `places`; CR-689's removal of `foreman_title` (now used in `brief_foreman.py`).

## commands/brief.py, outside the markers (auto-merge leftover)
- `read_events` stayed imported and unused (the base moved its other user to `brief_parts`, CR-689 the last one to `brief_foreman`): lint failed, import removed.
- Folded into the CR's commit by a second rebase on d4fbaed8 stopped on that commit (`edit`), then `git rebase --continue`.

## Auto-merged files
- The other staged files keep CR-689's changes on top of the base's; no contradiction seen.
