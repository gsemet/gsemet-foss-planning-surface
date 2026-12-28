# CR-682 investigation
Smallest change: (1) the main gate lock and queue on a folder `chantier/elsewhere/` of the clone; (2) begin, then queue; a
5 min renewal that also says queued or running, replacing HOLD_MAX; (3) a richer end step (run dedupe, stopped, lease,
"recorded" mark, kept file, `--resend`); (4) heard time and clock at `cli.run`, waiting or silent texts; (5) one journal
line at a remote hand-back, fuller cleanup lines, cards and docs. Questions for the user: none. Risks:
- R1 A remote `--stop` would be refused during a handover.
- R2 Exit 4 does not say whether the result was recorded.
- R3 A resent result must be tied to the lease of its run.
- R4 Files already at the 400-line limit.
- R5 Begin-then-queue changes what is said and recorded while waiting.
- R6 Renewal seam, and where the gate state lives.
- R7 Tests, texts and figures that assert the old behaviour.

Paths are under `skills/chantier/scripts/cli/src/chantier/` unless they start elsewhere. Code read at `accfcaad`.

## Files and entry points

**1. Several gates per machine**
- `commands/gate_lock.py` `LongGateLock`, `gate_slots.py`, `gate_queue.py` use only `repo.changes` and `repo.store`. Give them a
  small object with those two: `(state_folder(clone)/"elsewhere", FolderStore(it))`. `next_merge_cr` then finds no batch and there
  are no `first-` marks, so the order is arrival, and the two machines cannot see each other's queue. Make the folder with parents.
- `clients/steps.py`: `_one_gate` goes. `gate()` sends begin, takes a slot, then runs, writing the run file and honouring the stop
  marker as `commands/gate.py` `_run_commands` does.
- `commands/served_steps.py` `_gate_begin`: add `parallel` (`long_gate_config(repo).parallel`) to `give("gate")`; drop
  `hold=HOLD_MAX`.

**2. Renewal, stop, first**
- A hidden `gate <cr> --step` form (say `alive`, with `queued` or `running`): it claims the lease and stores state and time in
  `core/places.py` `Place`. The client calls it from the waits of `LongGateLock` (an optional callback) and from a poll loop in
  place of `p.wait()`. A failed call is ignored. Interval `min(300, leases.ttl_seconds() / 2)`.
- `core/leases.py` `gate_keeping`, `gate_queue.py` `gate_state` (callers: `status/gate.py`, `commands/activity.py`, `board/crs.py`):
  for `c.environment`, answer `gate running on <name>` or `gate queued on <name>` from that state while it is younger than the TTL.
- `--stop` on the Driver's machine: `slot_of` + `gate_run.ask_stop` on the local folder. The live gate command sends the end step
  with `stopped` [command, name]; if it is dead, the stopper sends it from the run file (the rule of `gate_run.stop_gate`).
  `_gate_end` logs it as `_finish_stopped` does.
- Main machine, `commands/gate.py`: `--first` returns before `_refuse_away`, so for a remote CR it now says "no long gate waiting".
  Both `--first` and `--stop` must name the machine.

**3. Result that cannot be sent**
- `GateResult` gains `stopped` and `lease`. `_gate_end` skips a `run` already logged for that CR (events of the batch), and gives
  `give("recorded", run)` once it is logged or already there. `clients/held.py` `receive` ignores unknown `given` keys.
- Client: write the result under `chantier/elsewhere/` before the first send; delete it only on `recorded`. `--resend` is a new
  flag in `declare/gate.py`; it sends each kept file of the CR with `--step end` (the server runs `gate` only as a step:
  `board/cli_run.py` `judge`).

**4. Heard, waiting, silent, clock**
- `clients/elsewhere.py` `caller` adds the machine's UTC time; `core/observation.py` `Caller` gets the field (`extra="ignore"`,
  so an older Board accepts it). Run `just protocol-schema` (`tests/test_server_protocol.py` compares byte for byte).
- Stamp in `board/cli_run.py` `run`, one place for every command, refused ones included: heard per machine and CR, and the skew,
  in `core/environments.py` under its lock. `_entry` keeps only known fields and `register` replaces the entry: add them to
  `Environment` and keep them on a new login. Append the `clock:` line to the reply there when over 60 s.
- One new module for "waiting or silent" (open wait: `core/waits.open_counted`; or an unread `msg@1` of kind `blocked` from the
  unit: journal seqs against `inbox-read` events, as `commands/msg.py` `inbox` does). Used by `status/due.py` `_reclaims` (waiting:
  no item; silent: the new text, same `Due` kind), `commands/batch_status_rows.py` `_working_tail`, and `leases.line` (also
  "N min left"). Test `c.environment`, and a lease not ended.

**5. Hand-back line, cleanup, texts**
- `commands/driver.py` `handback`, after the batch is saved (not nested in its lock): when `observation.environment()` and the CR
  is ready or blocked, `msg.tell(...)`. Own kind (say `handback`) added to `msg.WAKES`; the `msg` command's `KINDS` does not change.
- `commands/tidy.py` `_cleanup`: paths from `c.places[env]`, clone from `environments.find`, "not pushed" from the kept observation
  (the test of `commands/take_environment.py` `_left_behind`). No observation: give no command. `commands/closing.py` `_elsewhere`
  becomes the same lines at `close`. `endpause.py` prints these lines and writes none; keep it so.
- Texts: `references/topics/remote-driver.md`, `trouble-gate.md` and `trouble-gate-t3code.md`, `lost-silent.md`, `lease.md` (not
  `cr-driver.md`); `docs/gates.md` (the "one long gate at a time" paragraph); `AGENTS.md` "no setup" (queue and kept results);
  `CONSTITUTION.md` "Fifth exception", "`lease`", "`msg` and `inbox`", "The end of a batch's last CR", and its opening list of
  files; `scenario/README.md`; `scenario/run_scenario.py` `remote_driver`.

## Risks

**R1 Handover.** `served_steps.gate` calls `handover.refuse` for every step, and the renewal's `claim` refuses a suspended lease.
Main lets `gate --stop` work during a handover (`help lease`). The stopped end step must skip both.

**R2 Recorded or not.** Exit 4 is both a recorded FAIL and an unreachable or failing Board (a 504 included). Delete the kept file
only on the explicit `recorded` mark, never on the exit code.

**R3 Lease of the run.** `--resend --lease <n>` could be given a newer number after a reclaim. The spec says a result whose lease was
taken over is refused `claim lost`: compare `GateResult.lease` with the CR's lease. `gate` without `--lease` carries none.

**R4 400 lines** (`tests/test_code_targets.py`, functions 50). `core/leases.py` 400, `commands/driver.py` 399,
`core/records.py` 399. Put new fields in `Place`, not `CrEntry`, and new logic in new modules; `handback` and `leases.line`
need room made. No import cycle: `leases` already imports the gate modules inside `gate_keeping`.

**R5 Begin before the slot.** Today the lock comes first; begin now comes first, to get `parallel`. So the phase `gate <names>` is
recorded while queued (main does the same), and the head is bound before the wait (main too: a commit made meanwhile ends `moved`).
Create the log before the lock, so "waiting for the long gate of" has a file. A slow or hung renewal delays only the loop that
watches the gate, never the suite.

**R6 Derived from the hold and TTL.** `HOLD_MAX` (90) stays for `lease hold`; only `served_steps.py` stops using it. TTL 600,
renewal 300: one lost renewal leaves no margin, as the spec accepts. The interval must follow `CHANTIER_LEASE_TEST_TTL` for C3.
The gate state must expire with the TTL and be cleared by the end step.

**R7 Old assertions.** `tests/test_remote_driver.py` (the "not checked and not removed" line, the "on other machines" line),
`tests/test_remote_steps.py` (`--stop` refusal; the second-gate refusal "a long gate of CR-102 runs on this machine", which becomes
a wait; `steps._one_gate` used directly; `NOT_RECORDED` text). `tests/test_brief_bytes.py` figures. The scenario unit
`remote-driver` has a 90 s budget and takes 59 s alone (`scenario/README.md`): C9 and C10 need very short gate commands.

## Questions for the user

None. The spec lists none for the Chief of Staff, and the choices above are means, to review at the PR.

## Evidence plan

- Kind: CLI behaviour and texts (`status`, `next`, `lease`, `gate`, cleanup lines, cards). No new web page or diagram.
- Before and after: at the base, a second remote gate is refused, `--stop` is refused, an unsent result says "run the gate again",
  a silent or waiting remote Driver gets the main machine's reclaim item, and cleanup says "not checked". At the head, the spec's
  lines.
- Technique: in-process tests on `tests/remote_world.py` with a fixed clock and the lease test seams for C1 to C8, in the existing
  `test_remote_*.py` files; C9 and C10 in the scenario's `remote_driver` unit; C11 by the card and byte tests; C12 by the PR's
  `check` and `eval-dry-run` jobs, `just scenario (ubuntu-latest)` and the Windows `scenario` run the batch shape owes. `just mod`
  is not owed.
- Images: the screenshot guideline covers a command's coloured output. Text before and after is enough for the new lines; if the
  Verifier counts the `status` row as visible, capture it on made-up paths with a fixed clock.
- Cannot be shown: a real second machine, its sleep, a real network loss and real clock drift. They are stood in for by a second
  clone on one machine, a stopped Board and test seams; the PR says so.
