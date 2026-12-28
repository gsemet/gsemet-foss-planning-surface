# CR-684 investigation (read only; base da23d6f9; no test or gate run)

Smallest change: the client adds per-call figures and the context size to `caller`; the Board stores
them per (machine, thread) in `batch.json` before the command runs; `cost_rows` turns them into rows.
Questions for the user: none. Risks (below):
R1 per-call prices; R2 row fields beyond the spec's list; R3 `since`; R4 context on T3 Code;
R5 tying, double count and moves; R6 record before the rails; R7 status row and "at least";
R8 whole batch reads "at least"/"not measured"; R9 privacy; R10 store of a remote task unknown.

## Smallest change

1. Client (`clients/elsewhere.py` `caller`, sent by `clients/remote.py` `_Sender`): new optional
   `Caller` fields, say `spend` and `context` (`core/observation.py`, `extra="ignore"`). `spend` on
   `round`, `gate --step end`, `ship`, `handback`; `context` on `round`, `note`, `phase`, `brief --note`.
   Only with a named profile and `$T3CODE_THREAD_ID`. Read `store.parts(thread)`, then
   `store.children` recursively, with `claude_paths` + `session_costs` (the same code as the main
   machine). Any failure becomes a cause in the figures; it never fails the command. Put this in one
   new module (e.g. `commands/cost/sent.py`: build there, turn into rows on the Board).
2. Board: one place, after `observation.receive` in `cli.py main`, records figures in a new
   `BatchRecord` field: key (machine, thread), CR, received time (Board clock); replace on the same key.
3. `commands/cost/sessions.py` `cost_rows` is the one point every reader goes through (`cost`,
   `status --refresh`, `pause`, `close`, live Board, retro). Price the stored figures there with
   `price_table`, set `parent`/`agent` as TaskWalk does, add the `unknown:` "at least" mark and the
   "no figures from <machine>" part. Add the rows before the "no priced calls" checks.
4. Text: `(Mac, figures of HH:MM)` and `at least` on the CR line of `cost --by cr`
   (`commands/cost/command.py` `_line_text`) and of `status` (`commands/batch_status_rows.py` `_cr_row`).
5. `commands/context_size.py` `driver_context_line`: a CR held elsewhere prints the received size
   through `limits_text` (which already adds `; maximum reached`).
6. Docs: CONSTITUTION.md (Fifth exception; "No setup, the files written and the network"; new
   section), `docs/costs.md`, `docs/server-api.md` (`caller` row), `docs/proofs/t3code.md`,
   `references/topics/remote-driver.md`. The spec's "AGENTS.md no setup bullet" list actually lives
   in CONSTITUTION.md "No setup, ..."; AGENTS.md's bullet only points there.

## Files and entry points

All under `skills/chantier/scripts/cli/src/chantier/`.
- Send: `clients/remote.py` (`_Sender.__call__`, `_refused`), `clients/elsewhere.py` (`caller`),
  `clients/gate_step.py` (`_deliver`, `--resend`, `--stop` also send `--step end`), `clients/upload.py`
  (frame size: `board/api/times.py` MAX_FRAME, 4 MiB).
- Receive: `cli.py` `main`, `core/observation.py`, `core/records.py` (records keep unknown keys).
- Read and price: `costs/t3code.py`, `commands/cost/t3rows.py`, `commands/cost/sessions.py`,
  `costs/sessions.py` (`session_costs`, `_tail_context`), `costs/transcripts.py` (`_price`, `usage`).
- Readers of the rows: `commands/cost/breakdown.py`, `shares.py`, `receipt.py`, `command.py`;
  `commands/batch_status.py` (`refresh_for_check`, `record_costs`); `commands/close_cost.py`.
- Tests: `tests/t3_world.py` (made-up store), `tests/remote_world.py` (second machine),
  `test_remote_driver.py`, `test_cost_t3code.py`, `test_context_line.py` (all in `scripts/cli/tests/`).
- Scenario: `scenario/run_scenario.py` `remote_driver` (line 3872; unit `remote-driver`, budget 110 s).

## Risks

- R1. Pricing is per call: `claude-haiku-5-5` above 100,000 prompt tokens, and a project's
  `long_context.above`. Sums per kind cannot give C1's "same amount". The Driver's machine may not
  know the Board's thresholds (external surface). Exact: send per call (model index, time, five token
  counts; tens of KB), let the Board band them with its own thresholds and store sums per band.
  Storing only priced rows would stop a later `prices:` entry from pricing an unpriced model.
- R2. `cost --explain`, the summary, the receipt and `record_costs` read `calls`, `timed`, `expired`,
  `untimed`, `wakes`, `wake_context`, `peak_context`, `compactions`, `by_model`. The spec's list (and
  C2 "only the listed fields") has none of them. Without `calls` a row counts as nothing. These are
  numbers, not text: include them (or derive them from the per-call list) and name them in the Fifth
  exception and the PR. 5-minute and 1-hour cache writes stay separate (two prices).
- R3. TaskWalk counts from the batch's `created` time; the client has no batch record. Per-call times
  let the Board apply `since`; summed figures cannot be filtered afterwards.
- R4. On T3 Code `context_size.py` measures nothing today, even on the main machine (`_measure`,
  `driver_context_line`). "Read as `context_size.py` does" needs `_tail_context` on the Driver
  thread's own transcript. Do not change what a main-machine Driver prints (out of scope). The
  cards' "`context: not measured`: go on" stays true.
- R5. `$T3CODE_THREAD_ID` is the child thread; `agents set` records the task id. Tie figures by the
  command's CR, and give the Driver row the recorded agent id (`_cr_agents`, `driver_units`).
  Drop the main store's `unknown` row for that agent, else it is listed twice. `agent` events carry
  no machine: after a move, do not drop an unknown of a Driver that really ran on the main machine.
  De-duplicate agent ids across sent threads (a worker's own `gate` would send its subtree again).
  `CrEntry.environment` is empty after a move back: machine and time come from the stored figures.
- R6. `round_` calls `refresh_for_check` before its lock, and a budget refusal ends the command:
  figures must be saved before `args.fn`, kept even when the command is refused (C7).
- R7. The `status` row prints `$x.xx` only, no `at least`; it changes only for CRs with a Driver
  elsewhere. `cost_usd` updates at a refresh only (`refresh_for_check` reads only with a budget or a
  release amount), so the time shown must be that of the figures inside the printed amount. The
  Board's CR head (`clients/web/js/panel/head.js`) shows no `at least` either: leave it unless wanted
  (then read `DESIGN.md`).
- R8. Any `unpriced` key makes the batch total "at least", the orchestration share "not measured"
  and the receipt list an unread part. This stays true after hand-back (spec). Check that the mark
  does not turn a batch with complete figures into "share not measured" by accident; today's
  behaviour with such a Driver is already that.
- R9. TaskWalk and subagent rows put the thread title or the meta `description` in each row: never
  send it (C2). Causes must carry no path or id (the closed record is published; `batch.json` is
  gitignored).
- R10. Untested (`docs/proofs/t3code.md` line 211): what each store holds for a `delegate_task` with
  `target.environmentId` (the main store's task row; whether the remote store links the Driver's
  workers as children of `$T3CODE_THREAD_ID`). C8 must record both; a different shape changes R5.

## Questions for the user

None.

## Evidence plan

Kind: command output (`cost`, `status`, `round`/`note`/`phase`) and what crosses the network.
- Before (base `chantier/batch-37/cr-689-...`): a CR held on "Mac" reads `unknown: ...` in `cost` and
  `context: not measured`. After: `at least $X (Mac, figures of HH:MM)` and the sent size. Same
  made-up store and two machines (`t3_world` + `remote_world`); paste both outputs as text in the PR.
- C1-C7: in-process tests, few and parametrized. C2: a marked sentence, path and title in the made-up
  store and transcripts appear nowhere in the request body or `batch.json`. C1: one haiku call over
  100k so the long tier is compared.
- C9: the `remote-driver` scenario unit. C10: PR check, `eval-dry-run` jobs, `just scenario`; no
  `just mod`.
- C8: real read on mediacenter (user's yes O-83) with a throwaway surface and Board; compare the CR
  line with `cost` run there, record R10. If it cannot run, the PR says UNVERIFIED.
- Screenshots: none planned (plain command text; no board page changes). PR line:
  `No screenshot: the change is in command text, shown as text`.
- Cannot be shown: providers other than Claude; a Driver's spend after its last sending command.
