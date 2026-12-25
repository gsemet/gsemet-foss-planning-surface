# CR-678 investigation (read only, head 2b48d4b5 = base branch of CR-675)

Smallest change: record keeps `status: blocked`, reason `handover: O-n`, plus one `handover` object on the CR; published rows derive state `handover`. New `core/handover.py` (one refusal helper, one proof cut) and `commands/orders_handover.py`; no new CR status, no git write. Three coder passes (end of file).
Question Q1 (user): does a long-gate waiver given before the handover survive the return? Default proposed: no; the return drops it and says so.
Question Q2 (user): C9 needs a real T3 session opened by hand with the pasted block. Will the user run it, and when? A Driver cannot show it alone.
Risk R1: a `blocked` CR reads as "waits for the user" in many places.
Risk R2: proofs that survive the cut (direct gate/verdict readers, delta copies).
Risk R3: no single chokepoint for the refusals.
Risk R4: reaching the paused Driver on T3 Code is unproven.
Risk R5: the fingerprint taken at the order can be stale once the Driver has paused.
Risk R6: files at the 400-line limit, and values derived from the slot count and card bytes.
Risk R7: drop or merge while the Driver is alive and the user has work in the worktree.

Paths below are under `skills/chantier/scripts/cli/src/chantier/` unless they start with `references/` (under `skills/chantier/`). Line numbers are at 2b48d4b5. Nothing was run: no test, gate or chantier command. No Python file mentions "handover" today.

## How the analogues work

- **order hold** (`commands/orders_hold.py`): `_check_holdable`; if working, `leases.end`, status `blocked`, `blocked_reason "held: order O-n"`; `b.touch(held=..., stacked=False)`, `leave_stack_starts`, log `hold` with `from`. `unhold` places it on top with `unheld:`. Handover copies the status move only: it must not set `held`, `stacked=False` or leave the stack.
- **order record** (`commands/orders.py`): `order` -> `_ordered` (changes lock, surface lock, `RenderedBatch`) -> `apply_order` (`orders_apply.HANDLERS`, `CR_ORDERS`, `Word` in `orders_word.py`) -> `_record_order` -> line `[chief-of-staff→foreman] order O-k: ...`. `applied=False` means the Foreman still has work; `_order_done` sets `done`, needs `--epoch`, logs `order-done` with the order id only. `w.unchanged` records no order.
- **conflict_cut** (`commands/crs.py:84`): index of the last `ship` with a conflict; `carry_at`, `judged_gate`, `judged_verdict` read `events[cut+1:]`. `gate_passed` (`core/heads.py`) and `last_verdict` (`crs.py:334`) are NOT cut: they match by head only.
- **takeable** (`status/words.py` `takeable`, `status/takeable.py`): a per-CR `Track` fed by events; grounds ROUND, WAIT, UNHELD, CONTEXT; cleared blocked CRs come before queued ones. A new RETURNED ground therefore gives "first free slot before queued" with no extra ordering.
- **leases** (`core/leases.py`): live, not confirmed, ended. `claim` is the usual write check; `require`, `refusal`, `renew_read` (handoff, log, wait show) and `renewed_in_session` (gate, forge-stack) are side paths. `agents set <cr> -` ends only a LIVE lease (`agents.py:80`), so a suspended one stays.
- **msg lines** (`commands/msg.py:82-100`): `journal.append` of a `msg@1` event, audience `session:<steering key>` else `role:steering`, `wakes` for some kinds; `delivered()` says whether a watcher is subscribed, else `NOT_DELIVERED`. Text in `forge/schemas_msg.py` `msg_text` is worded "from {unit}'s Driver": add a branch for the two order kinds (`kind` is an open string). The order exits 0 even when not delivered (it is recorded).

## Files and entry points, by "What changes"

**1. order handover**
- `declare/orders.py` (kind help, `--unreachable`), `commands/orders_word.py`, `orders_apply.py` (HANDLERS, CR_ORDERS: handover, return), `orders.py` (`applied`/`done`, printed block, `_order_done` marks `given` and logs with the CR).
- Refusals: queued, ready, `held`, `parked`, release, already open, no worktree (`crs.cr_worktree`).
- Record: order, time, from state and reason, `worktree_print` (`rails_round.py:15`), sha256 of the CR's specification (`CrEntry.specification`), agent id (else the last `agent` event), `given`, `unreachable`, and the names of the `work/handover-*.md` already there. Model in a new module (`core/records.py` is at 391 lines).
- From `blocked`: `done` at once. From `working`: pending; `status/due.py` `_orders` words it as "send `pause handover: O-n`, then `order done O-n`".
- `--unreachable`: refused with no open handover; sets the mark, logs an event, records no order.
- Pasted block: reuse the `CLI ($CHANTIER):` line of `commands/brief.py`; host from `plugin_files.detect_host`.

**2. While handed over**
- `core/leases.py`: `suspended` derived from the open handover, in `liveness`/`line` (callers pass the unit; they need the CR), so `not_confirmed` is false (`status/due.py:299`, `batch_status_rows.py:56`, `batch_status_orders.py:49,54`).
- Refusal helper, called by: `commands/driver.py` `round_`, `handback` (`_check_not_held`, because a blocked hand-back skips `claim`); `driver_notes.py` note and phase; `gate.py` `gate` and `_record_step` (not `--stop`); `push.py` (CR and `--unit stack`); `delivery.py` `ship`, `verdict`; `msg.py`; `commands/leases.py` renew and hold; `waits.py` add and clear; `take_checks.check_take_all` (shared with `access`, covers `--reclaim`); `park.py` `_refuse`; `orders_hold._check_holdable`.
- Read paths that must renew nothing: `leases.renew_read`, `next_advice.py:66`, `access.py`.
- Slot: `rails.held` counts `working` only, so status `blocked` frees it with no change (also `core/surface_slots.py`; `lifecycle/session.py:54` sees the fall). `core/slot_series.py`: add the handover event kind to `FREEING`. `core/cr_times.py` `STATE_KINDS`: map handover and return to `blocked`, or the timeline bar keeps "working".
- Takeable: no ground while open (`status/takeable.py`, `words.comes_back`/`_cleared`, `core/idle_slots.py`). A wait left open before the handover, cleared by the forge reader, must not bring it back.
- Stack: skip the CR and those above it in `status/release_due.py` `restacks`/`marked_restacks`/`moved_restacks`, `status/due.py` `_restacks`, `commands/chain_check.py` `rebase_messages`, `commands/orders_apply.py` `restack_line`. Hold the `rebase:` until return. Check `forge_stack.py` create/rebuild: they act on the whole chain.
- End of batch: add an open handover to `core/endblockers.py`; the manual `pause` already refuses a `blocked` CR (`closing.py:92`).

**3. Paused Driver**: row `message-paused-driver` in `references/hosts/{t3code,claude-code,copilot}.json` and `references/roles.yaml`.

**4. User's session**: new `references/topics/cr-handover.md`, one cross line each way with `topics/handover.md`, `references/topics.json`.

**5. order return**
- In `orders_handover.py`. Git reads only: `worktree_print`; `status --porcelain`; pushed head = `refs/remotes/<remote>/<branch>` (as `push.py:49`, no fetch, no ls-remote); `log <before>..<after> --not <base>` so a rebase does not list base commits.
- Note check: a `work/handover-*.md` whose name was not there at the order (safer than mtime).
- Event `return`: heads, commits, pushed head, note, spec changed, or `not checked: the worktree is not on this machine` (then no note can be required).
- `leases.end`, reason `returned: order O-n`, clear the object; also mark a still pending handover order done (return before `order done`).
- Proof cut: one `after_return(events)` (drop each CR's events before its last `return`, so mixed-CR lists are safe), used in `conflict_cut`, `gate_passed`, `last_verdict`. `driver_checks._voided` (line 198) needs return wording besides the conflict wording.
- At the round limit print `order rounds <cr> --note <n>`.

**6. New Driver**: `commands/facts.py` `_cr_facts_head`/`_status_lines` (298 lines; shared by `handoff` and `brief`): order and date, user's commits, note path, `specification: amended by the user|unchanged`, `proofs: all owed again`. These must outlive the open handover, so read them from the `return` event. `references/topics/restart.md`. Take-after-return words: `status/due.py` `_take_command`.

**7. Proposals**: `references/topics/escalation.md` (line 7), `driver-question.md`, `ask-lines.md`.

**8. State shown**
- `status/words.py` (icon, severity, label, `_blocked_text`, which otherwise says "waits for the user"), `status/now_next.py` (`_apart_now_next` branch), `status/views.py` (at 400 lines), `status/steps.py` (history), `batch_status_rows.py`, `ready_line.py`, `next_advice.py`, `batch_status_orders.py`.
- Publish `state: "handover"` in `views.py` and `board/crs.py:142` rows; then `board/needs.py:64` and web `waitingForYou` exclude it for free.
- Web: read `clients/web/DESIGN.md`; `js/model/semantics.js` (STATE_ORDER, `vstate`), `js/model/columns.js` PROGRESS, `ui/parts.js`, `ui/icons.js`, `inbox/entry.js`, `i18n/en.js` and `fr.js`; reuse the amber `--state-waits` token. TUI (`live`): `clients/tui/model.py:309`, `boxes.py:98`, `screen.py:170`.
- `board/api/protocol.json` has no `label`/`lease` row keys, so `just protocol-schema` may show no diff unless the coder types a model. Run it and commit what it says.

**9. Cards, rules, docs**: `references/concepts.md`; one line each in `cr-driver.md` and `pruning-driver.md`; new `topics/cr-handover-driver.md`; `topics/order-verbs.md`, `orders.md`, `lease.md`, `lease-steering.md`, `lost-driver.md`; `CONSTITUTION.md` sections push (~320), lease (~337), msg (~353), git exceptions (~549, reads only); `docs/use-cases-foreman.md`, `use-cases-direct.md`, `views.md`; `scenario/run_scenario.py` (helpers `start_driver`, `commit`, `push`, `lease_cases` near lines 1024-1118).

## Risks

**R1: `blocked` readers.** `board/needs.py:64`, web `semantics.js`, TUI, `words._blocked_text`, icon and severity (red today), `commands/judge.py:54`, `orders_apply` `order note` ("take it back", wrong here), `park.py`, `orders_hold.py:125`, `driver.py` `live_cr` (accepts blocked + ready + agent), `rails.check_take` (accepts blocked). Grep `status == "blocked"` and `"blocked"` again after coding. A new status value instead would have more readers still.

**R2: proofs.** Direct readers: `delivery.py:211`, `carry.py:249-257`, `facts_gate.py:82-111`, `no_pr.py:131`, `status/advice.py:93-139`, `status/gate.py:142-171`, `judge_words.py:60`, `ready_line.py:93`, `driver_checks.py:362-366`. Cutting inside `gate_passed`/`last_verdict` covers them. Also `commands/brief_once.py`: the inspector's saved diff copy and the verifier's interdiff would give a delta where the spec asks a whole pass; ignore copies and verdicts from before the return. A gate waiver is a record field (`c.gate_waiver`), untouched by any event cut (Q1). Upper stack CRs keep their own carry rules (`across`); the spec asks nothing there.

**R3: refusals.** `claim` alone misses: calls with no `--lease`, a blocked hand-back, `wait` with `--epoch`, `stack`/QA unit numbers, `gate` with no lease, `ship`, `push --unit stack`. C2 should parametrize over every command and three lease cases. `git push` by the stack driver or a conflict resolver is stopped by words only, as is an agent running `order return` or `order handover`.

**R4: reaching the Driver (T3 Code).** `agents set` stores one id; `references/hosts/t3code.json` messages a Driver by `childThreadId` and cancels by `taskId`, so the recorded id may not be the one the user's session needs (the block can name the thread title to find instead). A session that did not start the child may be refused. A Driver that answered `paused:` has finished its task; the row `resume-subagent` (untested) says a send then starts a new task with a new `taskId`, which may notify the Foreman. If T3 refuses, C9 cannot be shown as written and the user must be told.

**R5: fingerprint.** The spec records it at the order, but the Driver can still write until it answers. Record `worktree_print` again at `order done` (for a CR given at once, the order-time one stands), else `return` refuses the Driver's own leftovers as the user's uncommitted work.

**R6: derived values.** Line limit 400: `views.py` 400, `leases.py` 397, `rails.py` 395, `records.py` 391, `driver_checks.py` 390, `driver.py` 388, `orders.py` 377. Slot count (`held`): surface load, Board slot history, idle-slot watch, `batch_status_rows.py:116`, `ready_line.py:214`, `access.py:132`. Card bytes: `tests/test_brief_bytes.py` `cr-driver` 8_200 and `pruning-driver` 11_100 (plus any other the run reports). `just test` budget: real-git return tests add time.

**R7: drop and merge.** With status `blocked`, `orders_drop.drop` takes the not-live path (CR cancelled at once) and never says "stop its Driver": print it when an agent is recorded. `orders_apply._merged`, `orders_drop.py` and `lifecycle/moveout.py:191` must clear the handover and end the lease. Check that batch-end cleanup keeps a dirty worktree (floor rule 5); not verified here. CR-676 edits some of the same cards: expect rebase conflicts, no dependency.

## Questions for the user

**Q1: a waiver given before the handover.** `order waive` lets a hand-back pass without the long gate. The spec cuts earlier gate passes, verdicts and reviews at the return (Q8), and does not say a word about a waiver. Should the return drop it, so the gate is owed on the user's changes unless they waive again (proposed), or keep it?

**Q2: the real T3 Code run (C9).** It needs a session opened by hand with the pasted block, on a scratch project. Will the user open it, and at what point of the CR?

## Evidence plan

Kind: CLI behaviour, plus cards and a web state. New `skills/chantier/scripts/cli/tests/test_order_handover.py` (in-process CLI, `batch_helpers.py`, a real git worktree and bare remote for return), parametrized. Before, at 2b48d4b5: `order handover` exits 2 as an unknown kind.

| Id | Shown by |
| --- | --- |
| C1 | test: working and blocked in stack, series, parallel; each refusal, record file unchanged |
| C2 | test: command x right/wrong/no lease, record unchanged; `gate --stop` and reads renew nothing |
| C3, C4 | test with a moved clock or prepared expiry: `lease`, `status`, `next --epoch`, watcher step; requested then given |
| C5 | test: held count, surface load, slot history, takeable order, restack lines, `push --unit stack` |
| C6 | test on real git: each refusal, normal, unchanged, worktree absent |
| C7 | test: earlier gate and verdict, then `handback ready` refused (moved head, same head, clean rebase); rounds |
| C8, C10, C11 | test: journal line with and without a subscribed watcher, both modes; unreachable mark; drop, merged |
| C9 | real T3 Code run on a scratch project, transcripts kept (Q2, R4) |
| C12 | `just docs-screenshots-pr` on the demo, fixed clock, en and fr, laptop and phone, captions with 7-char SHAs; "before" is the same record at base, which shows it as blocked |
| C13 | `chantier gate <cr> scenario`; brief byte sizes before and after |
| C14 | Verifier reads every hit of `order handover` |

Cannot be shown: another linked T3 environment unless one is available (`UNVERIFIED`, Known gaps); direct messages on Claude Code and Copilot (rows stay untested); that no agent will run the orders without the user's word (words only).

## Coder passes

1. **Record and commands**: `core/handover.py`, `orders_handover.py`, handover/return/unreachable/`order done`, suspended lease, refusals, slot and takeable, proof cut, msg line, drop and merge, end blockers. Tests C1, C2, C4, C6-C8, C10, C11.
2. **What shows**: status and STATUS files, `next`, `handoff`/brief lines, due and restack hold-back, history, Board, web, `live`, i18n, DESIGN.md, screenshots. Tests C3, C5; C12.
3. **Words and proof**: cards, new topics, `topics.json`, host rows, `roles.yaml` (`just roles`), CONSTITUTION, docs, scenario, byte figures. C13, C14; then the long gate and C9.

Pass 2 depends on pass 1's record shape; pass 3 on the command words. All three stay in one PR.
