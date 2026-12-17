# CR-645 verification

Head: e5d79bdbc3c6b8108d8d103e1ca0cbe049756897

Method: a throwaway scratch project (own git repo, 4 queued CRs, stack, 2 slots, Foreman mode), run with the worktree's code (`uv run --no-sync --project <worktree> chantier`, cwd the scratch project, never the live planning folder); removed at the end. The live batch-36 events were only read.

Gates (not re-run): `gh pr checks 682` at e5d79bd: 8 of 8 pass (just check x5, eval-dry-run x2, scenario ubuntu). Long gate log 20261216-234927.log, first line `gate CR-645 branch ... head e5d79bdbc3c6b8108d8d103e1ca0cbe049756897`, result pass at that head (`handoff` facts). Driver note: `before first push at e5d79bd: just check-changed origin/main: pass`.

## Claims (all judged at e5d79bd)

1. `next` prints one take item naming every takeable CR in order: PASS.
   - `next --epoch 1`, 4 queued CRs: `due: a free slot (0 of 2 held): take now, in this order, as far as the slots go: CR-101, CR-102, CR-103, CR-104 (`take CR-101 --epoch 1`). The user's priority note on a CR goes before this order. Only an unmet `after`, a hold or a park keeps a CR back; in doubt, send `chain <cr> after <cr>: <reason>` and take the next one`.
   - CR-103 `after` CR-101 and CR-101 held: list became `CR-104, CR-102` (unmet after and hold left out).
   - Cleared CR: CR-104 blocked `rounds:`, then `order rounds CR-104 --note 4`: `CR-104 (cleared: round granted), CR-102 (`take CR-104 --note "escalate: rounds" --epoch 1`)`. After `order note CR-104 --note "rounds exception: restack red"` the command became `--note "rounds exception: restack red"`. Cleared first, own ground named, first CR's full command.
   - `order slots --note 0`: no `due: a free slot` line (only order lines).
   - Not exercised by hand (carried to unit tests/long gate): direct-mode wording, wait cleared, unheld-while-working, context grounds, `agents set` step, surface hold-back.
2. `order hold` / `order unhold` on a queued CR: PASS.
   - `order hold CR-102`: `CR-102 held (order O-1): queued, out of the order until the user's `order unhold CR-102`; no Driver to stop, no `take` for it`; `status` row `step: held (order O-1)`.
   - `take CR-102 --epoch 1`: `error: CR-102 is held (order O-1): only the user's `order unhold CR-102` releases it`.
   - `take CR-103` (after held CR-101): `error: CR-103 waits for CR-101 held: ...`.
   - `park CR-102`: `error: park: CR-102 is held (order O-1): the user's hold, not a park`.
   - `order unhold CR-102`: `CR-102 unheld (order O-2): queued again; back on top of the stack; takeable once its `after` is met (no stack driver to take it, no `--note`)`; the list then ends with CR-102 (placed after the others, as the top of the stack).
   - Note: `status` still prints the word `queued` in the state column of a held queued CR; the held mark is in the step text. Not judged a failure (spec names `words.step`/`phase_text`, not the raw status word).
3. Slot watcher's idle-slot line: PASS.
   - Scratch events shifted 30 minutes into the past (prepared data, scratch only); `watch --stream --after 0` as a host background task, seat holder session: after one check cycle it printed once `watch: slot idle since 23:54: CR-102 takeable; for the Chief of Staff: tell the Foreman to take them now (`next --epoch`), or to record the dependency first (`order after`; `order hold` only on the user's word); ask the owner nothing`. Waited a further ~85 s: still 1 line (once per episode). Time is local (UTC+1).
   - Before the shift (a minute old) the `watch --once` run printed nothing.
   - Detail: the shipped tail adds `` (`next --epoch`)`` to the spec's example text; harmless, the cards test and code agree.
   - Not exercised by hand (unit tests `test_watch_idle.py`, scenario lines 3151-3165): 19/20 minute edge, direct tail, Foreman watcher silence, surface hold-back restart.
   - The watcher started the scratch board (PID 44852, port 8766): stopped with `POST /api/v1/call/board.stop` (answer `stopping: true`), entry gone from `chantier/board.json`, the port refuses connections (curl exit 7), PID gone; the watcher's host task stopped with TaskStop.
4. `retro draft` prints `idle slots:`: PASS.
   - Scratch: `idle slots: 32 min, 32 min of it with every slot free, in 2 episodes` then `- 2026-12-16 22:53 UTC, 1 min: CR-101, CR-102, CR-103, CR-104` and `- 2026-12-16 22:54 UTC, 31 min: CR-102, CR-104` (the two episodes are split by the slots-0 order); no `home:`/`count:` fields on the idle lines. `--write` not run by hand (it only appends the same lines to the draft; covered by `test_retro_draft.py`, in CI).
   - Real data, read-only, the code's `idle_slots.episodes` over batch-36's `events.jsonl` up to 2026-12-16T04:56:02Z (418 of 1587 events), with `surface_inputs.for_batch` inputs: episodes `21:34:47 to 22:03:23` (28 min 36 s, spec 29) and `22:47:04 to 04:56:02` (368 min = 6 h 09, 82 min = 1 h 22 with every slot free), CR-637..CR-644 named. Both required episodes found within one minute. A third, 8-second one (21:04:04, CR-636) also shows.
5. Stack driver's take line holds no slot: PASS on code and gate, not by hand.
   - Could not make a ready CR with a PR in the scratch project without a forge. Text in `stack_upkeep.py:36`: `; it holds no slot: start it now, even with every slot held`; the shipped scenario (gate log's scenario results `scenario-20261217-000101-12268.md`, 10 matches of `holds no slot`, checks at `run_scenario.py` lines 8331 and 8451) plays it in the real flow, and `test_stack_due.py` / `test_next_stack_upkeep.py` pin it. Accepted as the gate pass at this head.

## Not judged

- PR description (not asked in this pass).
- Parts 1 board tag, `stack_final.py`, cards (part 7) by reading: covered by `test_takeable*.py`, `test_cards_free_slots.py` and the green CI at the head.

Wording: 0
