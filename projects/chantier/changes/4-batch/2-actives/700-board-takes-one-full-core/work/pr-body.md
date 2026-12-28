## Summary

The Chantier Board took about one full core all day on Windows, even with nobody using it: after each
change to any planning file, agents' throwaway files included, it walked the whole project and checked
every path again. Also on Windows, one failed connection could leave the Board running but no longer
listening, so that only killing the process cleared it.

## Deliverables

- An idle Board now takes under 3 % of one core on a test surface with a large project.
- After a failed accept the Board listens again on the same address and port, and the connections
  already open stay open.
- A change request's "N files" figure no longer counts its `work/scratch/` files; the panel's file
  list still shows them.

The "N files" figure in the panel head and on the card, before (`3988a0c`) and after (`2abebe7`), on
demo data with three made-up scratch files on both sides:

| Before (`3988a0c`) | After (`2abebe7`) |
|---|---|
| ![before 3988a0c](https://github.com/user-attachments/assets/f1a18282-7d34-40c3-8e23-204f9e703674) | ![after 2abebe7](https://github.com/user-attachments/assets/15379dd7-8300-4e83-9dd6-62fd123bbf32) |

Measured on Windows 11, percent of one core over 90 s, a test surface with no remote, 8 connections
and a `--seat`:

| Case | Before | After (at `2abebe7`) |
|---|---|---|
| No file changes | 9.34 | 2.05 |
| One scratch file written every 5 s | 58.88 | 2.31 |
| A gate log growing every second | 5.79 | 2.58 |
| A status file rewritten every 10 s (no target) | 65.52 | 4.24 |

One walk of the large project's planning files, to see whether anything changed (median, warm cache): 22.248 s before, 0.020 s after.

## Blast radius

The change touches how the Board reads planning files and how its server listens. A change the walk
missed would leave a page stale until the next followed change. A plain revert restores the previous
behaviour.

Grade: 2

## Autonomous decisions

- After a failed accept the Board opens a new exclusive listening socket, rather than retrying inside
  the accept call: a retry never releases the port, so "the port was taken" could not be detected.
- Reopens are at least 1 s apart, and after 5 refused tries the Board stops cleanly, so that it never
  spins.

## Known gaps

- On Windows, a file a program keeps open may show only once it is closed: the folder listing gives
  an old size and time until then.
- The panel's file list shows scratch files as they were when it read the folder; its `work/` folder
  heading counts what it lists, so it can exceed the "N files" figure.
- **UNVERIFIED:** the CPU of a real, long-running Board with real projects.

<details>
<summary>Details</summary>

## Changes

- The walk takes each entry's size and time from the folder listing (a new store method), skips a
  change request's `work/scratch/`, and takes files under `work/gates/` by name only. The file watch
  opens no walk for a change the walk leaves out.
- The server's loop reports the failed accept; the Board then opens a new listener on the same port.
- The documentation says which files the Board does not follow.

## Human decisions

- Idle means that nothing the Board shows changes, scratch writes and a running gate included: at
  most 3 % of one core over 90 s.
- The "N files" figure leaves out scratch files, which the file list still shows.
- If the Board cannot listen again because the port is taken, it says so and stops cleanly.

## Impacts

The "N files" figure of a change request can be lower than before. A scratch file added while a panel
is open shows at the next opening, or when the "N files" figure next moves.

## Test plan

- [x] New or changed tests (the failed-accept test fails on the previous code)
- [x] Local gates at `2abebe7`: the long gate `scenario` passes. `just check-changed` on the same code before the commit: 5406 passed, 39 skipped, and 2 timing tests failed on a fully loaded machine (WebSocket waiting limit, griller stop); both also failed in reruns on the base branch.
- [x] Evidence: before at `3988a0c`, after measured again at `2abebe7`: 2.05, 2.31, 2.58 and 4.24 % for the four cases, one walk of the planning files 0.020 s. A `WinError 64` caused by real clients that reset their connection was reproduced: the previous code stops listening, this one keeps serving (checked at `2abebe7`).
- [x] Review: approved at `2abebe7`
- [x] Verified at `2abebe7`
- [x] CI green at `2abebe7`

</details>

## Internal references

CR-700.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
