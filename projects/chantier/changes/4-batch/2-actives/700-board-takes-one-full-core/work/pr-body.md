## Summary

The Chantier Board took about one full core all day on Windows, even with nobody using it: after each
change to any planning file, agents' throwaway files included, it walked the whole project and checked
every path again. Also on Windows, one failed connection could leave the Board running but no longer
listening, so that only killing the process cleared it.

## Deliverables

- An idle Board now takes under 2 % of one core on a test surface with a large project.
- After a failed accept the Board listens again on the same address and port, and the connections
  already open stay open.
- A change request's "N files" figure no longer counts its `work/scratch/` files; the panel's file
  list still shows them.

Measured on Windows 11, percent of one core over 90 s, a test surface with no remote, 8 connections
and a `--seat`:

| Case | Before | After |
|---|---|---|
| No file changes | 9.34 | 1.91 |
| One scratch file written every 5 s | 58.88 | 1.79 |
| A gate log growing every second | 5.79 | 1.93 |
| A status file rewritten every 10 s (no target) | 65.52 | 2.83 |

One fingerprint of the large project (median, warm cache): 22.248 s before, 0.022 s after.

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
- **UNVERIFIED:** a `WinError 64` caused by a real client; the tests inject it.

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
is open shows at the next opening.

## Test plan

- [x] New or changed tests (the failed-accept test fails on the previous code)
- [ ] Local gates at `2abebe7`: the long gate `scenario` passes. `just check-changed` on the same code before the commit: 5406 passed, 39 skipped, and 2 timing tests failed on a fully loaded machine (WebSocket waiting limit, griller stop); both also failed in reruns on the base branch.
- [ ] Evidence: before at `3988a0c`, after measured on the change before its last fix of the failed-accept path
- [x] Review: approved at `2abebe7`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>

## Internal references

CR-700.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
