## Summary

On T3 Code, the web board and the forge hub (one process, started by a session's watcher) went down each time the watcher's `Monitor` expired, every 30 minutes. While the watcher was re-armed, no merge, red CI, conflict or wait reaching a met state got to the steering session. After this change, on Windows, the board is started so that the end of the watcher's `Monitor` does not take it down, and the host's watcher row says the board outlives the expiry.

## Deliverables

The cause was measured first, under T3 Code's `Monitor` on Windows, and it is not the one first suspected (the job the `Monitor` puts the watcher in). The `Monitor`'s job has `SILENT_BREAKAWAY_OK | KILL_ON_JOB_CLOSE`, so the processes the watcher starts are not in it. The host ends the watcher's process tree by parent PID:

| Child started under `Monitor`, at its expiry | Result |
| --- | --- |
| `feed.spawn`'s flags as they were (new process group, no console window) | died with its live parent |
| the same plus `CREATE_BREAKAWAY_FROM_JOB` | died with its live parent |
| grandchild whose parent had already exited (either flags) | lived |

So a breakaway from the job is useless here, and the fix is a board with no live parent:

```mermaid
sequenceDiagram
    participant W as watcher (under Monitor)
    participant L as launcher (exits at once)
    participant B as board (uv run ... serve)
    W->>L: spawn(argv) - new process group, no console
    L->>B: Popen(argv), same flags
    L-->>W: the board's PID on stdout, then exit
    Note over W,B: at the Monitor's expiry the host ends W's process tree: B's parent is gone, B stays
```

- `hub/feed.py` `spawn`: on Windows the board is started through a short-lived launcher (`python -I -c`) that starts it, prints its PID and exits; `spawn` returns that PID as before, so the watcher's check that the recorded server is the one it started keeps working. macOS and Linux are unchanged (a new session).
- The board still stops by its own rules (its seat leaves, 30 minutes with no client); only the end of the watcher's `Monitor` no longer takes it down.
- The `Monitor` way of the T3 Code `run-watcher` row says the board outlives the expiry and that the watcher run again at the expiry links to it from the cursor in its command.

## Blast radius

Grade: 1. One function on Windows, a host-row line and docs; macOS and Linux paths are untouched. A plain `git revert` restores the previous start.

## Autonomous decisions

- The fix is the process with no live parent, not the breakaway flag the specification named, because the proof showed the breakaway does nothing (the specification's decision that the proved cause is the one fixed).
- The launcher is a short-lived Python process of the CLI's own interpreter, not a scheduled task, a service or WMI: nothing is installed or left running by it.
- `-I` (isolated mode) for the launcher, so no module of the working folder shadows its imports.

## Known gaps

- The `run-watcher` row and its ways stay `untested`: only a later eval's report that shows the board up across a real watcher's `Monitor` expiry proves it. Here, the real watcher was not run across an expiry; the board started by the same `feed.spawn` under a live parent was observed across a 30-minute `Monitor` expiry (see Test plan).
- `chantier webui` under a 30-minute `Monitor` showed nothing either way: its board stops by itself 30 minutes after its start with no client, the same minute as the expiry.
- The long gate (`scenario`) is green on Ubuntu in CI at `7753422`; its run on Windows is the Driver's local gate at that head, recorded in the hand-back.
- macOS and Linux were not changed and not tried; CI covers the tests only.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/scripts/cli/src/chantier/hub/feed.py`: `spawn` on Windows starts the board through a launcher that exits (`LAUNCHER`, `LAUNCH_S`).
- `skills/chantier/references/hosts/t3code.json`: `run-watcher`, `Monitor` way, one more `means` line (the board outlives the expiry; re-arm links from the cursor; never arm before the expiry).
- `docs/proofs/t3code.md`, `## run-watcher`: what was seen, and that the row turns proved only by an eval's report.
- `AGENTS.md`: the hub paragraph names the launcher and why.
- Tests: `test_watch_board.py` (the start's flags, faked `Popen`), `test_spawn_windows.py` (real start on Windows with a tree kill by parent PID, and its control), `test_host_rows.py` (the new row text).

## Human decisions

- The cause is proved on Windows first; if it is not the job's breakaway, the change fixes the proved cause and says so.
- macOS and Linux start the board as before.
- The board still stops by its own rules; only the `Monitor`'s end no longer takes it down.
- The T3 Code row turns `proved` only by a later eval's report, not by this change.
- `AGENTS.md`'s hub paragraph names the way the board is started.
- The Windows test is a real start in the suite that `just check` runs, skipped elsewhere.

## Impacts

On Windows with T3 Code, the board and hub keep running when the watcher's `Monitor` expires, so forge events keep reaching the steering session while the watcher is re-armed. No visual change.

## Test plan

- [x] New or changed tests (the real-start test fails with the old direct start: its control child dies with its starter): `test_spawn_windows.py`
- [x] Local gates at `5d8fb4e`: `just check` (3500 passed, 39 skipped) and `just eval-dry-run` (31 of 31 cases)
- [x] Evidence: the proof of the cause (children and grandchildren, the `Monitor`'s job limits) at `ee292ca`; under a 30-minute `Monitor` on Windows, with a stand-in for the watcher kept alive as the board's parent, the board started with the old spawn (`ee292ca`) was dead after the expiry and the one started with the new spawn (`5d8fb4e`) was alive after it
- [x] Review: approved at `5d8fb4e` (round 2; round 1 approved at `ee292ca`, the base it was judged on, uncommitted), carried to `7753422` (no change since the review but the committed doc edit)
- [x] Verified at `7753422`: a stand-in watcher started the real board with `feed.spawn`; after a kill of its whole process tree by parent PID the board was alive and `chantier webui` printed `board already running`; the control (a direct start with the same flags) was dead
- [x] CI green at `7753422`: `just check` on Ubuntu, macOS and Windows, `just eval-dry-run` and `just scenario` on Ubuntu all pass

## Internal references

CR-555 the-board-and-hub-survive-the-watcher-s (batch-33). Proof notes: the CR's notes; the Coder's `work/coder/r1.md`.

</details>
