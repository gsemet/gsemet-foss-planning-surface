# CR-707 investigation
Smallest change: `round_limit` = max(max_rounds + 2, own value) and `round` prints `escalate:` above max_rounds;
`order add --repair [--asked A-<k>]` and its due line; one pure "approved and verified" fact passed to
`waits_for` and the idle-slot replay; then the card, topic, host-row and doc text.
Questions for the user: none.
Risk R1: the Inspector's approval note does not name the pushed head.
Risk R2: a repair CR at the bottom becomes a stacked CR's base before it has a branch.
Risk R3: the wait rule has a second replay, and readers that hold no events.
Risk R4: many values and assertions derive from the limit of 3.
Risk R5: `--asked` as specified accepts any old ask.
Risk R6: with CI before the Verifier, the chained start fires in narrow windows.
Risk R7: card word budget, and a grill rule that contradicts "in text".
Risk R8: under a started release, the repair CR lands above it.

## Files and entry points

`CLI` = `skills/chantier/scripts/cli/src/chantier`, `REFS` = `skills/chantier/references`. Branch equals base (dbfd71f2).

### 1. Rounds
- `CLI/core/records.py` `round_limit` (~367): `max(max_rounds + 2, c.rounds or 0)`.
- `CLI/rails.py` `check_round` (~387): budget is already checked first; only the message can stay.
- `CLI/commands/driver.py` `round_`: add the `escalate:` line when `c.round > max_rounds`.
- `CLI/status/takeable.py`: drop `EXCEPTION` and `Track.exception`; add a flag "latest blocked hand-back starts `rounds:`" (set in `_handback`, reset at `take`) so `ground` clears it below the limit.
- `CLI/status/ready_line.py` `batch_line` (~206): `rounds 3 + 2 escalated`; list an own value only when it exceeds max_rounds + 2.
- `brief coder` already prints `escalation:` (or "none of its models is available") at every start (`CLI/commands/brief_start.py` ~56): M1 to M6 need no code.
- Cards: delete `REFS/topics/rounds-exception.md`, its `topics.json` entry, its name in `chief-of-staff.md` "Rare cases" and in `order-verbs.md`; then the files the spec lists.

### 2. Repair CR
- `CLI/declare/orders.py`: `--repair`, `--asked` (exclusive with `--fix-for`, `--release`).
- `CLI/commands/orders.py`: `_check_own` allows own `add --repair`; validate the ask inside the lock before `apply_order`; `_ordered` runs `refresh_for_check` for it too; `_record_order` puts `asked` on the event (events accept extra keys, no schema change).
- `CLI/commands/orders_word.py` `Word`: two fields. `CLI/commands/orders_apply.py` `_add`: after `join_cr`, redistribute the open CRs' `order` numbers with the new one first, as `orders_reorder.reorder` does; ended CRs keep theirs. All modes, so it is taken before queued CRs (`takeable` sorts by `order`).
- `CLI/commands/joining.py` needs nothing: a `3-ready` folder with no specification already joins on its request (`lifecycle/stages.py::prepared_cr`).
- `CLI/status/due.py`: new item beside `_orders`: a `question batch repair <folder>:` ask at least 20 min old with no order sent since; `due()` already fills the epoch. `--clock` pins the time for tests.
- Cards: new `REFS/topics/repair-cr.md` + `topics.json`; `foreman.md`, `chief-of-staff.md`, `ask-lines.md`, `order-verbs.md`.

### 3. Chained start
- `CLI/rails.py` `_met`/`waits_for` (~193-230), `_refuse_unmet` (~362, new wording), `check_take`. The new clause applies to ids of `c.after` of a non-release waiter only, not to the series predecessor (Q6).
- New pure function in `core` (verdict events of the CR below + its entry): `working` or `blocked`, `pr`, not held/parked/handed over/marked, verdict `VERIFIED` or carried at `c.head`, approval note after the last `round`, no `round` after the verdict. It needs `judged_verdict`/`carry_at` from `CLI/commands/crs.py`: move them down to `core` rather than have `rails` or `core/idle_slots` import `commands`.
- `CLI/stacks.py::stack_start` already starts an unplaced dependent on its highest open dependency's branch: no change.
- Events with a head: `verdict`, `ship`, `push`, `carry`.

### 4. Questions in text
- `chief-of-staff.md` line 3; `ask-questions` rows of `REFS/hosts/{claude-code,copilot,t3code}.json`. The rows are read by Griller and Researcher too: the limit must name the Chief of Staff.

## Risks

### R1. The approval note's head is not the pushed head
`REFS/topics/cr-path.md` records `r<n> inspector approved at <head>` before the commit; the commit's SHA comes in a later note (`r<n> approved at <head>, committed as <sha>`). Matching the approval's head to `c.head` would refuse every normal CR. Meet the spec by binding the head through the verdict only, and requiring an `inspector approved at` note after the latest `round` event. No code reads these notes today, so C10/C11 tests must use the card's real note forms.

### R2. A stacked CR's base before the repair has a branch
`chain` (`stacks.py::in_order`) includes queued CRs with no PR, and `stack_base` for a `stacked` CR takes the CR just below it, PR or not. Placing the repair CR first makes the lowest stacked CR's planned base the repair's branch, which is on no remote; `ship`, carry, `forge-stack` and `off_place` read it. Today no order puts a queued CR under a stacked one. Smallest fix: the stacked rule skips a CR that is not `stacked` and has no `pr` (as `stacked_on` already asks for a PR). C8 should assert the lowest stacked CR's base right after the add.
Also: `stack <cr>...` renumbers unnamed CRs above the named ones (`commands/delivery.py` ~272), so a join before the repair is ready moves it up until the `insert:` note places it; and `_stack_pieces` gives no stack ask while an unready repair CR sits at the bottom (consistent with "merge the repair first").

### R3. Second replay and callers without events
`core/idle_slots.py::takeable_now` replays the `after` rule itself with `DONE`; it needs the same function over the events fed so far (head from the last `push`/`ship`), or the idle alarm disagrees with `take`. `waits_for` callers to feed: `rails.check_take` (via `commands/take_checks.py`), `status/words.waits`/`takeable` (events are replayed only when a CR is blocked today), `commands/batch_status_rows.py` ~74, `core/environment_slots.py` ~186, `commands/leftover.py` ~49. A default empty set keeps each signature small, but every caller left on the default is a disagreeing reader (C11).

### R4. Values derived from max_rounds / round_limit
- `idle_slots` computes `t.limit or round_limit(d, c)`: a user value of 4 would lower it. Use the same max.
- `ready_line` prints `settings.max_rounds` itself.
- Other `round_limit` readers follow with no change: `board/crs.py` 148, `status/views.py` 113, `status/words.py`, `commands/facts.py`, `commands/orders_handover.py` ~312, TUI `boxes.py`, web `semantics.js` (falls back to `batch.max_rounds` only for a card with no `round_limit`). The Board and `facts` will read `n of 5`.
- Text stating the old rule, beyond the spec's list: `concepts.md` "three per CR" (~line 162), `docs/cr-lifecycle*.svg` and texts "≤ 3 rounds", `docs/tutorial-claude-code.md` ~236-241 and `docs/agents-and-models.md` ~373 ("once per CR"), `evals/SCORECARD.md` C4 (rounds exception), `evals/claude-planted/RUNBOOK.md` F (the planted round limit now takes 5 rounds). Recommended: fix them in this PR.
- Assertions that will fail: `tests/test_rail_refusals.py` (`ROUNDS`), `test_takeable_grounds.py` ~62-70 (exception rows), `test_cli_runs.py` ~116, `test_ready_line.py` ~262; `scenario/run_scenario.py` ~1352/1372 (`of 3`), ~7293-7319 (`order rounds 4` no longer raises; `4 of 4`), ~10904 (`ready or merged`).

### R5. Which ask `--asked` accepts
The spec says "a recorded ask of this batch at least as old as the wait", so a stale unrelated ask passes. The due line needs the `question batch repair <folder>:` form anyway (it prints the folder): requiring that form in the refusal too costs one test and closes the hole. A CoS "no" is only an order note: the CLI does not refuse after it, the card must say abide.

### R6. Narrow window of the chained start
Order of a Driver's steps: `ship`, CI, `verifier`; a red CI is a round before the Verifier. "Verified with CI red or unread" therefore exists only when CI turns or re-runs after the verdict, or after a carried verdict (restack), or during the closing. A CR red for the common cause never reaches `VERIFIED`. Q5 keeps the order: no change, but C15 has to build that state, and the PR should not claim more.

### R7. Words and the grill
- Baseline for C14: `foreman.md` 1073 + `chief-of-staff.md` 1637 = 2710 words. About 80 words added must be cut elsewhere; `tests/test_card_homes.py` pins several homes on `foreman.md`.
- `REFS/griller-skill.md` line 20 requires "every question through the host's question tool"; a Chief of Staff grilling while its batch runs would contradict Q8. One clause there.

### R8. Started release
`core/releases.py::ranked` puts a CR a release does not wait for above that release, and `release_waits.arrive` adds the CR only to unstarted releases (a started one gets the `order after` line). "Below every CR that has not ended" does not hold then; the spec leaves the release's rules standing. Test the unstarted-release case; print the existing way out for the started one.

## Evidence plan

Kind: CLI behaviour and card text. One visible effect with no web code change: a default batch's Board card reads `n/5`.

- Behaviour (C1 to C12): parametrized in-process tests in the existing files, `--clock` for the ask's age. Before: the same commands on the base refuse round 4, refuse the chained `take`, know no `--repair`. Fast gate `just check-changed origin/chantier/batch-38/cr-705-show-on-a-card-the-machine-its-change-re`.
- Cards and docs (C13, C14): quoted lines from the shipped files; `wc -w` at base and head, both counts in the PR body.
- C15, C16: `chantier gate CR-707 scenario`, the night added to `scenario/run_scenario.py`; the `check` jobs of the PR.
- Matrix, transcript of `round` and of `brief coder`'s `=== start` block, one throwaway planning folder per cell under the Verifier's `scratch:` folder (`m1/` to `m7/`), host set as `tests/test_playbook_escalation.py` does:

| Cell | Setting | Result to show |
|---|---|---|
| M1 | claude, shipped list | rounds 4 and 5 with `escalate:`, shipped escalation model |
| M2 | copilot | same, `claude-opus-5.6` |
| M3 | t3code with `--offered` | same, first offered entry |
| M4 | list in `chantier.yaml` | first usable entry |
| M5 | no `escalation:` line | rounds run, note `no escalation on this host` |
| M6 | list with no usable model | "none of its models is available", CR stops, no Coder |
| M7 | max_rounds 2 | rounds 3 and 4 escalated, 5 refused |

- Screenshot: one desktop before/after of the Board's batch view on `docs/demo/` (`just docs-screenshots-pr`), clock fixed, images looked at for user name and home folder; one pair per docs diagram if the SVGs are edited. `just mod` not owed (no `hooks/` or `types/` change).
- Cannot be shown: a real night with an unresponsive Chief of Staff, the escalated model actually running on each host, and the Chief of Staff really asking in text (card text only).
