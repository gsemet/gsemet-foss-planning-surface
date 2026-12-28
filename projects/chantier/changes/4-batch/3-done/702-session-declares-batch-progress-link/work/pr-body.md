## Summary

A T3 Code interface can read a batch's progress from the Chantier Board, but it cannot know which Board and which project a thread is about. Only the session knows. On T3 Code, the CLI now prints the address the session writes alone in its thread: the read-only link of its project, marked `#t3progress`.

## Deliverables

On T3 Code, these two lines are printed. Every other host's output is unchanged.

```text
On its own line in your thread, write the address below alone and bare: copy it, never retype it, never give one as an example.
progress link: http://<address>:<port>/?k=<read key>&p=<project id>#t3progress
```

No screenshot: the change is two plain text lines in a command's output, shown above; no page of the Board changes. The printed address opened in Chromium ends on the project's page with a read-only key, and the Board refuses writes made with it.

They come from `open`, `seat take`, `foreman transcript`, `board`, `web` and a `watch` that starts the Board as it starts (one that starts a Board later in its run prints none). The instruction lives only in the CLI's output, so no brief grows and no other host reads it.

## Blast radius

Several commands share the new builder and `board`/`web` output is no longer cut at ten lines, so a revert is simple but the change is not local to one command.

Grade: 2

## Autonomous decisions

- T3 Code only: the `#t3progress` mark means nothing elsewhere and each printed line costs tokens.
- The CLI builds the whole address and prints the instruction with it, so the model never composes one.
- The address holds the read key, with the same exposure as the read-only link; a new key revokes it.
- Nothing is printed, with no error, when there is no running Board or no read key.
- The address names one project, with no every-project form: no role follows every project yet.
- Two threads steering the same batch may both declare it: this is wanted.
- `board` and `web` print their whole output: the two new lines would otherwise push an already running Board's last lines past the ten-line cut.

## Known gaps

- A Board restarted, moved or given a new key from elsewhere leaves other threads on the old address until their next command that prints the line.
- Resuming a paused batch prints no new line.
- A session working through a profile (a Board on another machine) gets no line.
- Reading the line and showing the progress is the T3 Code interface's side, not in this change.
- **UNVERIFIED:** no separate real T3 Code thread was seen writing the address in its own message and opening it from there. The CLI's side was shown with a real T3 Code session's variables, with a Board already running and with one started by the watcher.
- The read-only page shows no visible read-only mark, although the Board's docs describe one; this was already so before this change. The Board still refuses writes.

<details>
<summary>Details</summary>

## Changes

- `board/start_lines.py` builds the two lines, or none: off T3 Code, with no live Board, no read key or no project, or for a command run for a client through the Board or a server.
- `board/command.py`, `commands/webui.py`, `commands/opening.py`, `commands/seat.py`, `forge/feed.py` and `forge/watch.py` call it.
- `CONSTITUTION.md`, `docs/chantier-web.md` and `docs/server-api.md` describe the line, the read of the Board's record and the address's form.
- The Board itself is not changed.

## Impacts

On T3 Code, the output of the commands above is two lines longer. The address holds the read key and is meant to stay in the thread.

## Test plan

- [x] New or changed tests (they expect the two lines, which the previous code never prints)
- [x] Local gates at `4603d77`: `just scenario` pass; the PR's CI is the pre-push gate
- [x] Evidence: before at `e716089`, after at `4603d77` (carried from `7cad382`)
- [x] Review: approved at `4603d77` (carried from `d9fe5f6`)
- [x] Verified at `4603d77` (carried from `7cad382`), except the item marked UNVERIFIED in Known gaps
- [x] CI green at `4603d77`

</details>

## Internal references

CR-702, "On T3 Code, a session declares its batch's progress link".
