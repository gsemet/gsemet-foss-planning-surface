# CR-678 verification: NOT VERIFIED
Head: d6ad733cb4c1bec8ad3f15c53b3e0bfe0f151173
Failed: C12, with spec sections 2 and 8 (heading "C12"): Chantier Web counts a handed-over CR with an open answer or approval wait as "waiting for you"
UNVERIFIED: C9 (heading "C9"): needs a T3 Code session opened by hand by the user
Other claims: verified, see each heading. My own real-flow probe did not run ("Own probe").

## Sources, at d6ad733

- CI: `gh pr checks 725` all pass, run 51643201730, headSha d6ad733cb4c1bec8ad3f15c53b3e0bfe0f151173 (PR head re-read with `gh pr view 725`: same, open, draft). `just check`: ubuntu "5010 passed, 71 skipped", windows 1/2 "2519 passed, 22 skipped", 2/2 "2523 passed, 17 skipped". These runs hold `tests/test_order_handover.py` and `test_order_handover_records.py` (under `skills/chantier/scripts/cli/`). `eval-dry-run` ubuntu and Windows, `scenario` ubuntu: pass.
- Local long gate: `work/gates/20261224-183431.log`, first line `gate CR-678 branch chantier/batch-37/cr-678-take-over-a-human-takes-a-driver-s-work- head d6ad733cb4c1bec8ad3f15c53b3e0bfe0f151173`, last line `result: pass at d6ad733...`; `handoff CR-678`: `[x] long gate passed`.
- `before first push at d6ad733: just mod: pass (135/135)` (`hooks/register.tsx` changed).
- Scenario transcript, section "16g. A handover" (`scenario/results/scenario-20261224-183436-31984.md`, line 19667): real CLI, real git worktree, bare origin. Cited below as "scenario".
- `work/verifier/pure.log`: my in-memory calls of the head's functions (`work/scratch/pure.py`). Cited as "pure".

## Own probe

`work/scratch/probe_flow.py` (log `work/verifier/probe-flow.log`) stopped on the Windows path length under the scratch folder, in `gate` code this CR does not add:

    UNEXPECTED exit 4 (wanted 0) for ('gate', 'CR-101', 'quick', '--lease', 1)
    error: git rev-list --count aa194e26e8e509aa231503bcca0dc44c701b2d80..8ccb8a168bdc7e2fd1f5bfd88d86968521b3aa04: fatal: failed to stat 'aa194e26e8e509aa231503bcca0dc44c701b2d80..8ccb8a168bdc7e2fd1f5bfd88d86968521b3aa04': Filename too long

No shorter folder or other workaround was taken; the scratch project is removed. The real flow is proved by the scenario and the CI tests instead.

## Claims

C1: VERIFIED at d6ad733. `test_handover_refuses_and_records_nothing` (queued, ready, held, parked, release, no worktree) and `test_the_slot_is_freed_...` (parallel/blocked, stack/working, series/working), CI pass. `commands/orders_handover.py:39-62` also refuses "already handed over" (names the order and `order return`) and any other status, before any write. The mode and state pairs are not fully crossed by tests.

C2: VERIFIED at d6ad733. `test_the_cr_waits_for_its_return_and_every_driver_command_records_nothing`, CI pass. Scenario line 19766 `[x] during a handover the Driver's round is refused and its lease reads suspended`; output `CR-111 is handed over to the user (order O-1, since 18:05 UTC): nothing recorded; only their order return CR-111 gives it back`. pure: same text, exit 2. Not exercised: that `access <cr>` renews nothing (read of code only).

C3: VERIFIED at d6ad733. pure: lease past its expiry and past a hold reads `suspended since ... (handover O-7)`, `not_confirmed: None`; `take` ground for the handed CR `None`. `end_blockers: ['handed over to the user CR-2']`. Not exercised: a running watcher past the lease life.

C4: VERIFIED at d6ad733. Scenario 16g: `order handover CR-111` exit 0, `requested`; `order done O-1` prints `CR-111 is given to the user: the Driver has paused`. From `blocked`: `orders_handover.py:101` `given=None if asked else now()`, `asked = c.status == "working"`; records test (parallel, blocked), CI pass.

C5: VERIFIED at d6ad733. `test_the_slot_is_freed_and_the_returned_cr_is_owed_a_take_before_the_queued`, `test_nothing_restacks_or_pushes_above_a_handed_cr_until_its_return`, `test_a_release_done_asks_no_restack_above_a_handed_cr`, CI pass. pure: `FREEING: [..., 'handover', ...]` (slot history), `waiting(stack): ['CR-2', 'CR-3']`, returned CR ground `resume: handover O-7 returned`. Not exercised: the surface slot and "no slot free, it waits" for this state; both rest on the record reading `blocked`, the existing rule.

C6: VERIFIED at d6ad733. `test_return_checks_git_and_every_proof_is_owed_again`, `test_an_unreachable_driver_is_marked_and_a_return_elsewhere_says_what_it_did_not_check`, CI pass. Scenario line 19781 `[x] order return reads the user's pushed commit and note, and owes every proof again`; output `head c4f06a0 -> c0a427d, handover note: .../handover-20260101-0000.md`. Not exercised: a dirty worktree exactly as the Driver left it (read of `_read_work` only).

C7: VERIFIED at d6ad733. `test_a_return_still_owes_gate_and_verdict`, CI pass; `test_order_handover.py:222` asserts the `order rounds <cr> --note <n>` line. Scenario: `handback ready` exit 2, `no long gate passed at c0a427d... (the pass at c4f06a0 does not carry: the user took the CR over and returned it)`, `no verdict VERIFIED`; line 19851 `[x]` passes after a new gate and verdict. pure: before return `gate_passed=True verdict=VERIFIED`, after `False None`, carries `None`. Not exercised: a new Driver's round after `order rounds` at the limit.

C8: VERIFIED at d6ad733. `test_both_orders_tell_the_steering_session` and `test_both_orders_wake_the_steering_watcher`, CI pass. Scenario 16g prints the send-by-hand line with no watcher.

## C9

C9: UNVERIFIED at d6ad733. No real T3 Code run: it needs a session opened by hand by the user. No thread opened. The `message-paused-driver` host row stays marked untested.

C10: VERIFIED at d6ad733. `test_an_unreachable_driver_is_marked_and_a_return_elsewhere_says_what_it_did_not_check`, CI pass: mark recorded and shown, lease suspended, return works. A test on a prepared state, not on a Driver whose thread was really ended.

C11: VERIFIED at d6ad733. `test_a_drop_or_a_merge_ends_the_handover` (drop and merged, given or not), CI pass.

## C12

C12: NOT VERIFIED at d6ad733. The state shows in English and French (before/after pairs, `work/verifier/evidence/before-after.md`), but Chantier Web counts the handed-over CR as waiting for the user.
- Seen: `evidence/after-only-wait/triage-pc.png`, only open wait is the handed CR-144's approval: "6 in development · 1 finished · 1 blocked · 1 waiting for you" (expected 0). Log `work/verifier/shots-only-wait.log`.
- Cause: `clients/web/js/model/semantics.js` `crsAwaitingUser` keeps every `isOpen` CR with an `answer` or `approval` wait; `handover` is open, and `board/crs.py:157` still publishes its `open_waits` (status `blocked`). Used by `model/triage.js` and `views/batch-paused.js`.
- Against: spec section 8 "It is not counted among the CRs that wait for the user"; section 2 "never shown as ... an ask waiting for the user"; the CR's own `DESIGN.md`: "it is in no blocked count, in no "waiting for you" figure".
- Same cause, read from code (`views/kanban-cards.js`, `waitsMeta(c.open_waits)`), cut off in the phone image: the handed CR's Kanban card still shows its "waits: approval" chip.
- Correct elsewhere: Home "Waiting for you" 1 (was 2), Notifications has no CR-144 entry, `status` says "the user works on it" (not translated in the French web view, as "waits for the user" is not at the base).
- No test covers a handed CR with an open wait in the web counts.
- `live`: `evidence/live-tasks-box.txt` shows `handover CR-144` (text render of the real box).
- Protocol schema: `board/api/protocol.json` has no enum of CR states; no change needed.
- Look: each PNG opened; no username, no home folder.

C13: VERIFIED at d6ad733 (scenario and figures). `scenario` holds `handover_return` (53.9 s, 37 commands); `test_brief_bytes.py` diff: `cr-driver` 8_200 -> 8_300, `pruning-driver` 11_100 -> 11_300, CI pass. `git ls-tree -r -l` of `skills/chantier/references`: 250 files, 731,336 bytes at 2b48d4b -> 252 files, 739,510 bytes (+8,174). The draft PR body does not give these sizes yet (see Wording).

C14: VERIFIED at d6ad733. Read each shipped place naming `order handover` (`git grep`): topics `cr-handover`, `cr-handover-driver`, `escalation`, `ask-lines`, `order-verbs`, `orders`, `handover`, `lease`, `lease-steering`, `concepts.md`, the host rows (the unreachable mark only, on an open handover), `CONSTITUTION.md`, the docs, `DESIGN.md`, the scenario and the code. None starts a handover without the user's word.

## PR draft (`work/pr-body.md`)

No screenshots and no reference sizes in it. Once C12 is fixed, the pairs above (retaken at the new head) belong there.

Wording: Known gaps: "The long gate ran on Windows only; Linux and macOS are covered by CI alone." -> "The long gate ran on Windows here and on ubuntu in CI; macOS is not run before the merge."
Wording: Details, Changes: "the record, the one refusal text, the proof cut at a return." -> "the record and the one refusal text; the proof cut at a return is in `core/heads.py` and `commands/crs.py`."
Wording: Impacts: "A new order pair, a new published state, and a new suspended lease state." -> "A new order pair, a new published state, and a new suspended lease state. The skill references grow from 731,336 to 739,510 bytes; the CR Driver's brief budget goes from 8,200 to 8,300 bytes and the Pruning Driver's from 11,100 to 11,300."
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green"
