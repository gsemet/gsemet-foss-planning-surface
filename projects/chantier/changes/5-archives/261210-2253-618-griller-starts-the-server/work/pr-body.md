## Summary

A Griller in a plain session, on a machine where no surface server runs, could file and grill only locally. It now offers to start the server for its session: on a yes it runs a watcher of its own, which starts the server, whose writer publishes what the Griller records. A Chief of Staff that starts later on the same machine takes that server over.

## Deliverables

- `chantier watch --no-seat`: a watcher that takes no seat, starts the server when none runs, and wakes its session only for publication problems, the take-over and its own end.
- `chantier seat` prints the command in a session that does not hold the seat, with an external planning surface and no server or writer running.
- A Chief of Staff's watcher or `serve --seat` stops a server started this way and starts its own.

```
no server, Griller's yes         -> watch --no-seat -> server (no seat) -> writer publishes
Chief of Staff starts later      -> old server stops cleanly -> Chief of Staff's server serves
Griller's watcher                -> one line, relinks, keeps watching
server with no live writer, no,
or no watcher on the host        -> local, unpublished, as before
```

## Blast radius

Shared code of the watcher, the server start and the writer's choice of which projects hear its lines. A plain `git revert` restores the previous behaviour; servers and watchers already running keep the new code until restarted.

Grade: 2

## Autonomous decisions

- The writer sends its `sync-*` lines to a project with a seat or a running watcher, no longer with a seat only: a seatless watcher holds no seat and would otherwise never hear a publication problem.
- The server started this way is marked by a `serve --seatless` flag, recorded in its `server.json` entry.
- Two more marks: a seatless watcher holds a `<session>.noseat` file beside its lock, so it counts as no Chief of Staff's or Foreman's watcher, and a server started by a seat holder is marked `seated`, so the take-over line is said only when true.
- A seat of any project of the surface keeps the Griller's watcher from restarting a lost server, since that Chief of Staff serves the same surface.
- A seatless watcher ignores an issue claim held by its session; an issue Griller's watcher takes no server over and starts none.
- The two size limits on the cards' total text, and the size limit of the Griller's brief, are raised for the new text.

## Known gaps

- **UNVERIFIED:** no real host session was run: neither the offer by a Griller agent nor the wake of its session at a take-over. The host proof pages mark the take-over wake unproved on every host. The specification asks for this manual check before the change is called ready: it is still owed.
- A Griller that becomes Chief of Staff in the same session gets `watch: not running` and undelivered messages until its seatless watcher ends.
- A take-over during a publication conflict makes the new server report the conflict again, and the conflict line the Griller receives is still worded for a Chief of Staff.
- A take-over of a hung server refuses only after waiting up to 120 s for it to end.
- The seatless watcher's start line can still tell a Griller to restart a board of another version, which only a Chief of Staff does.

<details>
<summary>Details</summary>

## Changes

- The watcher gains the seatless mode: a start that ignores the seat once, no later start while the seat names a session, its own filter of journal lines and its end rules (`hub/watch_seatless.py`).
- A scenario step, `seatless_griller`, covers the server start, the publication and the take-over (`scenario/README.md`).
- The take-over reuses the clean `server.stop` of `serve --restart`.
- The Griller's card and topic, the three host rows, the seat, board and watcher topics, the project rules and the docs describe it.

## Human decisions

- No offline mode: a Griller with no Chief of Staff offers to start the server; a Chief of Staff started later takes it, and the Griller keeps or restarts its watcher.
- Publication is the server's writer; there is no one-shot publication command and the Griller runs no `sync now`.
- An isolated Griller files and grills only; the specification waits for a Chief of Staff.
- On a no, a server that does not start, or a host that cannot run the watcher: continue locally.
- A live Chief of Staff on this machine with no watcher: the Griller records nothing.
- The Griller's watcher tells only publication problems, the take-over and its own end; the end of a problem does not wake it.
- A server is started only at the start the user's yes covered, never after a take-over or restart while the seat names a session.
- A Chief of Staff's `serve --seat` takes the server over too.
- A server with a stopped writer gets no offer.

## Impacts

A Griller on a machine with no server can publish its work. A Chief of Staff starting on that machine replaces the server and says so in its start line.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `af4b818`: `just scenario` on Windows: pass; `just check-changed origin/main`: 4254 passed, 39 skipped
- [x] Evidence: before at `cd0e3b2`, after at `af4b818` (command transcripts on a throwaway surface)
- [x] Review: approved at `af4b818` (carried from `08f2999`: same tree)
- [x] Verified at `af4b818`
- [x] CI green at `af4b818`: every check passes but `just check (macos-latest, 2/2)`, still pending when this was posted (a macOS job does not fail the run in this project)

</details>

## Internal references

CR-618, batch-35. Built on CR-610 (merged).
