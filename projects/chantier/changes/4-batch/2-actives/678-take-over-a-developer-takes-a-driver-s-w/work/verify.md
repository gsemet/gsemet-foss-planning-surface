# CR-678 verification: VERIFIED
Head: 44914f4c6ff8786d3a0d55ee07a23fe6435034f0
UNVERIFIED: C9 (heading "C9"): needs a T3 Code session opened by hand; the user asked that it stay so
Also not shown: a handover talked through from another linked T3 Code environment (heading "C9")
C12, failed at d6ad733, now passes (heading "C12")
Noted, no claim failed (heading "Noted"): a forge `met` line for a handed CR still says "then take it back"
All other claims verified, see each heading.

## Sources, at 44914f4

- Restack since the d6ad733 pass, with conflicts: no earlier pass is carried; each claim is judged again here.
- CI: `gh pr checks 725` all pass, headSha 44914f4c6ff8786d3a0d55ee07a23fe6435034f0 (`gh pr view 725`: same, open, draft). `just check`: ubuntu "5036 passed, 71 skipped", windows 1/2 "2532 passed, 22 skipped", 2/2 "2536 passed, 17 skipped" (pytest's `testpaths` holds the handover tests). `eval-dry-run` ubuntu and Windows pass. `scenario` ubuntu pass, 9 of 9 units (gates 179/179, release 233/233, stack 338/338, parallel 325/325, series-deps 136/136, qa-driver 98/98, gitlab 48/48, direct 155/155, surface-board 413/413); its transcript is not an artifact. Job logs: `work/verifier/r4/job-*.log`.
- `before first push at 44914f4: just mod: pass (137/137)`.
- No local long gate is owed (stack, CR-678 is not the top); `handoff CR-678` lists `[ ] long gate passed`, and none was run.
- "probe": my real-flow run of the head's CLI on a scratch project, `work/scratch/probe_r4.py`, exit 0, `work/verifier/r4/probe-flow.log` (no `gate`, `ship` or `verdict`; the head never moves).
- "pure": my in-memory calls of the head's functions, `work/scratch/pure.py`, `work/verifier/r4/pure.log`.
- In my own logs the home folder prefix is replaced by `~`.

## Claims

C1: VERIFIED at 44914f4. probe: queued, no worktree and already handed over are refused (exit 2, way out named); handover from `working` and from `blocked` work. CI `test_handover_refuses_and_records_nothing` (queued, ready, held, parked, release, no worktree) and the slot test (parallel/blocked, stack/working, series/working). The mode and state pairs are not fully crossed.

C2: VERIFIED at 44914f4. probe: 43 calls (every refused command, `--reclaim` included, with the right lease, a wrong one and none) each exit 2 with `CR-101 is handed over to the user (order O-1, since ...): nothing recorded; only their order return CR-101 gives it back`; `gate --stop` exit 0; `lease`, `handoff`, `log`, `next`, `access` work; `record unchanged: True | events added: 0`.

C3: VERIFIED at 44914f4. pure: a lease past its expiry and past a hold reads `suspended since ... (handover O-7)`, `not_confirmed: None`. CI `test_the_cr_waits_for_its_return_...` sets the lease's expiry to 2020 and finds no `reclaim`, `Driver lost`, `not confirmed` or `stale` in `next` and `status`. probe: `next --epoch` lists CR-102 and CR-103 only. Watcher, read from code: a reclaim is due only for a `working` CR (`status/due.py:294-312`) and `forge/watch.py` reads no lease; no watcher process was run past a lease life.

C4: VERIFIED at 44914f4. probe: `requested` (`status`), then `order done O-1` prints `CR-101 is given to the user: the Driver has paused`; a `blocked` CR is `given at once: no Driver is at work on it`.

C5: VERIFIED at 44914f4. probe (parallel, slots 1): CR-102 is taken while CR-101 is handed over; after the return `take CR-101` is refused `no free slot`, and once CR-102 hands back `next` lists CR-101 (`returned by the user`) before queued CR-103. CI `test_the_slot_is_freed_...`, `test_nothing_restacks_or_pushes_above_a_handed_cr_until_its_return`, `test_a_release_done_asks_no_restack_above_a_handed_cr`. pure: `waiting(stack): ['CR-2', 'CR-3']`, `handover` in `FREEING`. Not exercised: the surface slot, which rests on the record reading `blocked`.

C6: VERIFIED at 44914f4. probe on real git: a dirty worktree is refused; a return with nothing changed exits 0, `blocked`, `returned: order O-2`. CI `test_return_checks_git_and_every_proof_is_owed_again` and the unreachable-and-elsewhere test (moved head, not on this machine); scenario section 16g (`scenario/run_scenario.py:4917`, user's pushed commit and note), in a passing unit. Not exercised: a dirty worktree exactly as the Driver left it.

C7: VERIFIED at 44914f4. CI `test_a_return_still_owes_gate_and_verdict` and scenario 16g. pure: before the return `gate_passed=True verdict=VERIFIED`, after `False None`, carried passes gone. probe: `proofs: the long gate, the verdict and the reviews are all owed again`, round unchanged. Not exercised: a new Driver's round after `order rounds` at the limit.

C8: VERIFIED at 44914f4. CI `test_both_orders_tell_the_steering_session`, `test_both_orders_wake_the_steering_watcher`. probe: with no watcher, both orders print `not delivered: no watcher subscribed ...` and `send by hand: ...`.

## C9

C9: UNVERIFIED at 44914f4. No real T3 Code run: it needs a session opened by hand by the user, and the user asked that it stay so. No thread opened. Host matrix: the linked T3 Code environment is UNVERIFIED too; Claude Code and Copilot take the unreachable path (C10), their host rows stay marked untested.

C10: VERIFIED at 44914f4. probe: `order handover CR-102 --unreachable --note "no answer"` records the mark, the lease stays suspended. CI `test_an_unreachable_driver_is_marked_and_a_return_elsewhere_says_what_it_did_not_check` (mark shown, return works). Both on a prepared state, not on a Driver whose thread was really ended.

C11: VERIFIED at 44914f4. probe: `order drop CR-102 --note ready` during a handover exits 0; the record reads `cancelled`, `handover` none, lease `ended`, no `suspended`. CI `test_a_drop_or_a_merge_ends_the_handover` (drop and merged).

## C12

C12: VERIFIED at 44914f4. Real web client, English and French, `work/verifier/evidence/before-after.md`.
- Only open wait is the handed CR's approval: "1 blocked · 0 waiting for you" (base: 2 blocked, 1 waiting); its Kanban card has no `waits:` line (base: "waits: approval" / "attend : approbation"); the paused banner names no CR (base: "1 CR waits for you: CR-144 (approval).").
- Home "Waiting for you" 1 (base 2), CR-144 "handover" and not under Blocked; Notifications has no CR-144 entry; graph node and PR list show "handover"; the Kanban card shows it by icon and tooltip (`state.handover`).
- CI `test_a_handed_over_cr_asks_the_user_nothing`.
- `live`: `evidence/live-tasks-box.txt` carried from d6ad733: `clients/tui/` unchanged to 44914f4.
- Look: each of the 20 PNGs opened; no username, no home folder.

C13: VERIFIED at 44914f4. `scenario` holds `handover_return`, CI pass; `test_brief_bytes.py` sets `cr-driver` 8_300 and `pruning-driver` 11_300, CI pass. `git ls-tree -r -l` of `skills/chantier/references`: 249 files, 730,953 bytes at ed0efd8 -> 251 files, 739,127 bytes (+8,174), the sizes the PR body gives.

C14: VERIFIED at 44914f4. `git grep "order handover\|order return"` (tests left out): `CONSTITUTION.md`, the docs, `concepts.md`, topics `cr-handover`, `cr-handover-driver`, `escalation`, `ask-lines`, `order-verbs`, `orders`, `handover`, `lease`, `lease-steering`, the Claude Code and Copilot host rows (the unreachable mark only), `DESIGN.md`, the scenario and the code. None starts a handover without the user's word; `escalation` and `ask-lines` only offer it.

## Noted

No claim failed for these; the Driver or the user may judge otherwise.

- A handed CR with an open forge wait (`approval`, `pipeline`, `merge`): if the forge reader sees it met, `status` still prints it. pure, at 44914f4: `forge saw approval met: CR-2 w1 (#14); for the steering session: wait CR-2 clear w1 --epoch <n>, then take it back`. Following it is refused (`wait clear`, C2), and `order return` clears the wait. Cause: `commands/wait_view.py` `open_keys` leaves out studies only. Met by spec section 2 only if that line is not read as showing the CR takeable.
- `status` and `handoff` still list the CR's open waits (`waits: answer`): the record's fact, no ask and no count.
