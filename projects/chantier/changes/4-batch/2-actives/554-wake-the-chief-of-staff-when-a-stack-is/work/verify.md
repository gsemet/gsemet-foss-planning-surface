# CR-554 verification

Head: 8f063e411fdf66f89cd288b07b8ab71e66342ed7

Every claim below was judged at 8f063e4 (`git rev-parse HEAD` in the worktree: `8f063e411fdf66f89cd288b07b8ab71e66342ed7`, clean `git status`). "Before" is the base branch `chantier/batch-33/cr-553-a-stack-batch-keeps-its-stack-up-to-date`.

## Real flow (spec section 7)

Setup: a throwaway in-project chantier repository under `work/scratch/p` (`git init`, a bare `origin`), `chantier init`, two CRs filed and triaged, `open ... --mode stack --direct --slots 2 --default-branch main` (batch-01, CR-101 and CR-102). `verifier/prep.py` then sets both CRs `ready` with a PR (`.../pull/950`, `.../pull/951`), no `stack_agent`, the batch `running`, the steering and Foreman key per case, and writes their ready `handback` events with `t` backdated N minutes. A board was started over the scratch project only (`serve --port 0 --stop-idle`); every CLI call ran from the worktree's code (`uv run --no-sync --project <worktree> chantier`), with `CHANTIER_HOST=claude`, `CLAUDE_CODE_SESSION_ID=sess-cos` (Chief of Staff, seat holder) or `sess-fm` (the batch's `foreman_transcript`), and real times (quiet 20 s). Each run hashed `events.jsonl`, `forge-journal.jsonl` and `batch.json` (sha256) before and after (`verifier/evidence/<x>-before.sha256`, `<x>-after.sha256`).

1. **The Chief of Staff's watcher tells the overdue stack once, in its first block (Foreman mode, 31 min).** At 8f063e4.
   Command: `prep.py ... 31 foreman sess-fm`; `timeout 80 chantier watch --after 4 --stream` (sess-cos).
   Output (`evidence/a-cos-watch-31min.out`): block 1 is exactly
   `watch: stack overdue: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready since 20:32; for the Chief of Staff: tell the Foreman that a `take stack` is due; ask the owner nothing`
   then `watch: batch-01 told up to cursor 4; still watching (...)`. Block 2 (about 40 s later) holds only `watch: forge check not made: the forge read failed: ... 'acme/demo'` (the hub's net on the fake PRs) and its `still watching` line: no second `stack overdue` line for the same CRs. `20:32` is the local time (UTC+1) of the hand-backs at `19:32:39Z`. Hashes: `diff a-before.sha256 a-after.sha256` → identical.

2. **At 29 minutes, no line.** At 8f063e4.
   Command: `prep.py ... 29 foreman sess-fm`; `timeout 50 chantier watch --after 4 --stream` (sess-cos; age 29:00 to 29:50 during the run).
   Output (`evidence/b-cos-watch-29min.out`): only the start lines; `grep -c "stack overdue"` → `0`. Hashes identical.

3. **The Foreman's watcher prints none.** At 8f063e4.
   Command: `prep.py ... 31 foreman sess-fm`; `timeout 50 chantier watch --after 4 --stream` with `CLAUDE_CODE_SESSION_ID=sess-fm`.
   Proof it is the Foreman's watcher: `python -c ... autostart.foreman_batch(repo)` under that environment → `sess-fm session_key sess-fm foreman_batch batch-01` (and `sess-cos ... foreman_batch None`).
   Output (`evidence/c-foreman-watch-31min.out`): only the start lines; `grep -c "stack overdue"` → `0`. Hashes identical.

4. **Direct mode: the direct tail.** At 8f063e4.
   Command: `prep.py ... 31 direct`; `timeout 45 chantier watch --after 4 --stream` (sess-cos).
   Output (`evidence/d-cos-watch-direct.out`):
   `watch: stack overdue: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready since 20:36; for the Chief of Staff: take it yourself (`take stack --epoch <n>`); ask the owner nothing`. Hashes identical (status of claim 5 run in between included).

5. **`status` prints the `stack overdue:` line with the same words.** At 8f063e4.
   Command: `chantier status --batch batch-01` on the state of claim 4 (exit 0).
   Output (`evidence/e-status.out`): `stack overdue: CR-101, CR-102 (https://github.com/acme/demo/pull/950, https://github.com/acme/demo/pull/951) ready since 20:36`, character for character the watcher's words (claim 4) after `watch: ` and before `; for the Chief of Staff:`. In Foreman mode (claim 1's state) `status` printed `... ready since 20:32`, the watcher's same words.

6. **The plain form tells it too, in its one block.** At 8f063e4.
   Command: `prep.py ... 31 foreman sess-fm`; `chantier watch --after 4` (plain, sess-cos) → exit 0 after telling.
   Output (`evidence/f-cos-watch-plain.out`): the Foreman-tail `stack overdue` line, then `watch: batch-01 still running: ... start again ...`. Hashes identical.

7. **Nothing recorded.** At 8f063e4. In every run (a to f) `events.jsonl`, `forge-journal.jsonl` and `batch.json` were byte-identical before and after (sha256 diff empty, `IDENTICAL`).

Board stopped: `POST http://127.0.0.1:57758/api/v1/call/server.stop` with `X-Chantier-Board-Key: <key>` → `{"ok":true,"status":200,"data":{"stopping":true,"pid":32012}}`; then `server` entry absent from `server.json` (`server entry present: False`) and `curl` to the address → exit 7 (no answer). Scratch project then removed.

## Code and rules

8. **AGENTS.md carries the spec's section 5 sentence verbatim, at the named place, and only that.** At 8f063e4.
   Command: a Python check joining the spec's quoted sentence and AGENTS.md's whitespace → `verbatim in AGENTS.md: True`; `("else it ends; " + sentence + " it ends when the project's seat") in AGENTS.md` → `True`. `git diff --stat <base>...HEAD -- AGENTS.md` → `1 file changed, 8 insertions(+), 1 deletion(-)` (the one wrapped line).

9. **`hub/watch.py` under 400 lines; `watch_stack.py` too.** At 8f063e4.
   Command: `wc -l hub/watch.py hub/watch_stack.py` → `382`, `77` (base: `400`). `pytest tests/test_code_targets.py` passed (in the 73 below).

10. **`watch.py`'s idle end unchanged.** At 8f063e4.
    `git diff <base>...HEAD -- tests/test_watch_stream.py | wc -l` → `0` (the tests untouched). `pytest -rA` of `test_the_idle_end_waits_for_no_batch_in_flight` (6 rows) and `test_the_idle_end_counts_from_the_last_moment_a_batch_was_in_flight` → all PASSED. The moved `Look.read`/`Look.idle` read as `_flight`/`_idle` did (diff read), with the overdue look added inside the same `SEAT_CHECK_S` read.

11. **Unit tests of the spec's section 7.** At 8f063e4.
    `pytest test_watch_stream.py::<the two idle tests> test_watch_stack.py test_code_targets.py test_brief_bytes.py test_card_homes.py` → `73 passed in 37.43s`; `test_watch_stack.py` rows `29 minutes`, `30 minutes, stream|plain|wake_every`, `a third CR`, `direct mode`, `the Foreman's watcher`, `a stack driver`, `a paused batch`, `a parallel batch`, `unreadable events`, and `test_the_cards_and_the_help_say_the_stack_overdue_line` PASSED.

12. **Gates and the PR description.** At 8f063e4.
    Long gate: `work/gates/20261202-204239.log` first line `gate CR-554 branch chantier/batch-33/cr-554-the-chief-of-staff-s-watcher-tells-a-sta head 8f063e411fdf66f89cd288b07b8ab71e66342ed7`, last line `result: pass at 8f063e411fdf66f89cd288b07b8ab71e66342ed7` (the earlier `20261202-202055.log` failed, the rerun passed, as the handoff notes say; not rerun here). `gh pr checks 538`: `just check` (macos, ubuntu, windows), `just eval-dry-run`, `just scenario (ubuntu-latest)` all `pass`; `gh pr view 538` → head `8f063e41...`, draft, base the CR-553 branch. The description's table, choices, autonomous decisions (the `watcher-events.md` home, `overdue_words`) and known gaps match the diff and the runs above.

Note (not a failure): `Look._overdue` reads the events with `records.read_events(repo.store, repo.batches)` where the spec wrote `repo.batch_dir(d.id)`; the real runs above show it reads the open batch's events.

VERIFIED
