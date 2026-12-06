# Verify CR-552 "Make the slow-autosave save tests deterministic"

Head: 03f310fd700b2447e0ebd85d2b96aaff23cce870

All probes ran in a detached probe worktree (since removed), never committed; probe diffs and outputs
are in `verifier/evidence/` (paths below relative to it). Base = ed0b76c8 (parent of the head).
Build `npx tsc -p .`, run `node --test out/test/session/saveCommand.test.js`.

## C1. Pre-change race exists at the base (judged at ed0b76c8)

- The spec's probe as written (100 ms `Date.now()` busy-wait before the first `settle()` of each test):
  both tests still PASS at base, 5 of 5 runs (`1-base-busywait-before-settle.txt`, diff
  `probe-busywait-before-settle-base.diff`). Reason: the stall fires the edit timer, but the 5 ms poll
  of `waitForSettled` must run again after the edit, and the 20 quick `setImmediate` rounds end before.
  So the spec's evidence recipe does not reproduce the race; this does not touch the CR's diff.
- A stall that lands inside `settle()` (two 100 ms busy-waits, rounds 1 and 2 of the first `settle()` of
  each of the two tests; `probe-stall-in-settle.diff`) reproduces the incident exactly at base:
  `2-base-stall-in-settle.txt`:
  - `AssertionError: the edit is not applied yet: no save  1 !== 0` (named test)
  - `AssertionError: the tracked save is not applied yet: no save  1 !== 0` (sibling)
  - pass 7, fail 2: only those two fail.

## C2. The same stall no longer breaks the tests at the head (judged at 03f310fd)

- Spec's recipe with `process.hrtime.bigint()` busy-wait of 100 ms before the first `settle()`
  (`probe-hrtime-before-settle-after.diff`): `3a-after-hrtime-before-settle.txt`: pass 9, fail 0.
- The in-settle stall of C1 (same probe, hrtime): `3b-after-stall-in-settle.txt`: pass 9, fail 0; both
  tests take about 200 ms (the stall ran) and pass.

## C3. The tests still check what they checked (judged at 03f310fd)

Probe replacing both `editGate.open();` lines (2 found) by `t.mock.timers.tick(2000);`
(`probe-nogate-after.diff`), `4-after-gate-never-opened.txt`: both tests fail, and on the later
checks, not on the "no save" ones: `AssertionError: the saved text holds the typed text` and
`AssertionError: the saved text holds the value`; pass 7, fail 2. The "no save" assertions passed.

## C4. 50 consecutive runs at the head (judged at 03f310fd, clean tree, fresh build)

`5-after-50-runs.txt`: `runs=50 pass=50 fail=0`.

## C5. Names, markers, positions unchanged; no src/ change (judged at 03f310fd)

`git diff --stat ed0b76c8 03f310fd`: `test/session/saveCommand.test.ts | 44 +++++--`, 1 file changed, 38
insertions, 6 deletions (`6-diff-stat.txt`): no `src/` path. `6-names-markers.txt` lists, at base and at
head, the same 9 test names, the same `@tests_req` lines (LIFE-173#S1/#S2) in the same order; only line
numbers shift (the two edited tests carry the added lines). The two tests keep both markers.

## C6. PR description claims (judged at 03f310fd)

- `gh pr view 616`: head `03f310fd700b2447e0ebd85d2b96aaff23cce870`, draft; body claims: test-only,
  `editGate` + `gate()`, mock timers for `setTimeout` and `Date`, "the previous tests failed under a
  stall" (C1), 50 runs 50 passes (C4), names/markers/positions unchanged and no `src/` change (C5).
- `just check` run by me in the CR worktree at the head (clean tree before and after):
  `check: total wall time 184.2 s`, `check: passed`; unit, requirements-lint, check-markers,
  check-exports, check-boundaries, check-limits passed (`7-just-check-at-head.txt`).
  (A first run in my probe worktree failed on `okfreq` not found, release tests and git-dependent unit
  tests: my probe worktree had no python environment, not the CR.)
- `$CHANTIER handoff CR-552`: head 03f310f, no long gate in `chantier.yaml`; no gate to run, none in the
  gate list with a pass to cite. CI per the notes (static, static-windows, security, viewer-graph,
  visual-scope pass at 03f310f) was not re-checked by me; no claim made on it.
- "Review: inspector approved round 1" is a handoff note, not re-verified here.

Background tasks: one probe run moved to the background by the host (id bm2ihes9e), stopped with TaskStop.
No other process started.

VERIFIED
