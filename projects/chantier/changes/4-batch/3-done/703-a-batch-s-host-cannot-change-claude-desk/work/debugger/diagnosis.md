# Diagnosis: long gate red at 51d3b37, `parallel (github)` 323/327
Cause: this CR's. Each claim now carries its host and pricing reads it (`claim_host`); the scenario's
Copilot section rewrites only `host`, so the claim stays `claude` and the Claude reader prices the batch.
Not red on origin/main 27bee4c. The `detect_host()` environment hypothesis is refuted.
Fix: the scenario fixture (`leased()`, scenario/run_scenario.py:6568-6578), not the product code.
open: "Not proved": the `parallel` unit was not re-run, on origin/main or with the fix.

## Reproduction (about 10 s)

`python "<work>/debugger/run_probe.py" "C:/Users/gaeta/Projets/chantier.worktrees/batch-38-CR-703" [ambient thread id]`

`probe_copilot_close.py` replays `close_refusals`' Copilot section (run_scenario.py:6557-6597) in two
variants: `as-scenario` (only `host` rewritten) and `claims-too`. It prints and never asserts: read the
exit codes. For origin/main, `git archive 27bee4cc` into a scratch folder and pass that folder.
Outputs: `probe-head-51d3b37.txt`, `probe-main-27bee4cc.txt`; summary in
`evidence/copilot-close-scenario-red.txt`.

## Evidence

- Head, `as-scenario`: the claim is `{'transcript': 'uuid-foreman', 'host': 'claude'}`; `close` exits 0
  and `close --unpriced` exits 2 with "the flag covers only ...". These are the gate's failures, text
  included: "exits 2: exit 0" (run_scenario.py:6586) and "exits 0: exit 2" (6592). The other two failed
  lines are the named checks on those two calls (6587 and 6593).
- Head, `claims-too`: exit 2 "cannot be priced", then exit 0 "Spent: unknown: copilot-session-usage
  cannot run: uv is not found". Both named checks' conditions hold.
- origin/main, both variants: the passing outputs. Its `ClaimRecord` has no `host` and
  `cost_rows` reads by `d.host`. The CR does not touch run_scenario.py.
- Code path: `seat.py` `_transcript` appends `ClaimRecord(host=session_host() or d.host)`;
  `core/stints.py` `claim_host` prefers the claim's host to `d.host`; `cost/sessions.py` `_read` picks
  the reader from it.

## The environment hypothesis

`detect_host()` (plugin_files.py:122) returns `CHANTIER_HOST` before any host variable. The scenario's
`World.env` sets `CHANTIER_HOST=claude` and pops `T3CODE_THREAD_ID` and `COPILOT_AGENT_SESSION_ID`
(run_scenario.py:391-402). The probe with an ambient `T3CODE_THREAD_ID` still records `claude`. So the
red does not depend on the session the gate runs in; CI's ubuntu job would be red too.

## Place to fix

The spec asks for this: "Fixtures that claim on `claude`, then rewrite `host` in `batch.json` ... must
give the claim the same host" (03-change-spec.md, "Existing tests that change"). It lists the four test
files and misses this scenario fixture. The product code behaves as part 4 says.

In `leased()`, return the claims with the same host, as `tests/batch_helpers.py` `set_host` does:

`"foreman_claims": [{**c, "host": "copilot"} for c in d["foreman_claims"]],`

That one place is enough: line 6585 writes `{**d, **leased(-3600)}`, the state both failing `close`
calls read; the write at 6563 is overwritten by each `refused(...)`. `state.write_text(base)` restores
the record. No other place in the scenario rewrites `host`.

## Not proved

The 24-minute `parallel (github)` unit was run neither with the fix nor on origin/main: the proof is the
probe, which matches the gate's exit codes and messages. The long gate at the fixed head settles it.
The "over budget" lines were not examined (the brief calls them timing warnings).
