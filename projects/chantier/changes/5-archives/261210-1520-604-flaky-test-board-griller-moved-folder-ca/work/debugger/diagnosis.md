# CR-604: the two FAILs of the local long gate at 055f277 (Windows)

Verdict: the CR's diff can cause neither. It changes one pytest file
(`skills/chantier/scripts/cli/tests/test_board_griller.py`, +5 -2), which `scenario/run_scenario.py`
neither runs nor imports. Both are timing races of the scenario's own checks on a slow machine.
Proof excerpt: `../../evidence/long-gate-flakes.txt`.

## Reproduction (mechanisms only, no scenario run, writes nothing)

    <worktree>/.venv/Scripts/python.exe -B <CR folder>/work/debugger/probe.py

Output on 2026-12-10, worktree code at 508a751:
`hold: asked 3 s, really live 2.1 s`, not confirmed 2.2 s later; and exactly the two
`watch: forge check:` lines (CR-103, CR-105) of the failed run.
The probe does not reproduce the load that opens each window; that comes from the logs.

## 1. parallel, "a live lease is never named"

Check: `scenario/run_scenario.py:6636-6639`. `lease two hold --minutes 1` with
`CHANTIER_LEASE_TEST_MINUTE=3`, then a new CLI process `next --epoch 1` must not name a reclaim.

Cause: the lease is live 2 to 3 s only. `leases.hold` sets `expires = after(3)`
(`core/leases.py:143`) and stamps drop the fraction of a second (`core/clock.py`, `FORMAT`).
The next `uvx --from ... chantier next` process must start and read the lease inside that.
Log: `live until 11:58:14 (renewed 11:58:11)`, then `next` says
`lease not confirmed since 11:58 (0 min ago)`. The CLI answered correctly: the lease had expired.

Place to fix: lines 6636-6640. Check "live is never named" under a hold that cannot expire during
the check (no `short` env: a 60 s minute), then take the 3 s hold for the lapse check
(`hold` replaces the expiry).

## 2. surface-board, "A's watcher, its batch paused, ends on the board's line, ..."

Check: `scenario/run_scenario.py:2838-2856`. It wants 2 lines: the `board wrote` line and the
cursor line. It got 4: the same two (cursor `--after 18`, as expected) plus
`watch: forge check:` for CR-103 and CR-105.

Cause: the watcher's net (`hub/watch_net.py`, CR-535). `wa` starts at line 2839, then the scenario
records CR-102, CR-103, CR-105 with three sequential `order merged` processes. At an
`events.wake_every` wake, at least 3-4 s after the watcher's start and while the hub is idle or its
read is older than 3 cycles (1 s each here), the watcher asks `prs.get` and holds one line per PR
merged on the forge and not held ended by the record. On a slow machine this check fell between
`order merged CR-102` and `order merged CR-103`: CR-102 is absent from the lines, CR-103 and CR-105
present. The lines are printed with the end block, after the board write, though both CRs are
recorded by then. The state of the hub's read at that moment is not logged (inferred from
`Net.due`, `watch_net.py`).

Place to fix: in the check (lines 2852-2856), drop the `watch: forge check:` lines before the
count; or, product side (out of this CR), have `Net.take` drop the lines whose CR the record now
holds ended: today it filters only at `ask` time (`_merges`), so a stale `order merged` ask can be
told.

## For the CR

Neither is CR-604's to fix; both are candidates for their own inbox item. A rerun on a less loaded
machine passes them unless the same window opens again.
