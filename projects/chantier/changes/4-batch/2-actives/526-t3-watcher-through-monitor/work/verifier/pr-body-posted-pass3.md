## Summary

A chantier session watches for what happens to its work (merges, red CI, board actions) through a long-running `watch` command. On T3 Code that command ended at every event and had to be started again, and when the host stopped it, nothing made sure it was started again, so a watcher could stay dead. The instructions now have an agent that has the `Monitor` tool keep the watcher running through it, with a 30-minute scheduled task for the periods where no other wake would restart it.

## Deliverables

On T3 Code, the session now picks the first "way" whose tool it really has. A way is a new, small entry of the host's data file:

```json
"ways": [
  { "tool": "Monitor", "means": ["..."], "mark": "untested" },
  { "tool": "a background command", "means": ["..."], "mark": "untested" }
]
```

The last way is the one for any agent. Adding a way for another agent is one JSON object and one paragraph of proof, with no code change.

| T3 Code | Before | After |
| --- | --- | --- |
| Agent with `Monitor` | the watcher ends at each event and is started again | streams through `Monitor` (`--stream`), re-armed at its 30-minute expiry while a batch runs or is paused |
| Agent without it | background command, ends at each event | the same |
| Watcher stopped by the host | restarted only when a heartbeat or a user message happens to show it | one 30-minute scheduled task (or the heartbeat, itself a scheduled task, never both) restarts it while a batch runs or is paused |
| No batch running or paused | restarted after 2 hours of silence | no task, no re-arm: the watcher starts at the user's next message |

Claude Code's row said `Monitor` runs with no timeout; it now says 30 minutes and arms it again at its expiry only while a batch runs or is paused.

What the command that prints a host's instructions shows for Claude Code, shortened:

```text
before (f2035ac)  `Monitor`, with no timeout, running the command ... as is
                  On the `no event for <name> in 2 h` line, start again at once
after  (051ad38)  `Monitor`, with its longest timeout (30 minutes), running the command ... as is
                  At the monitor's expiry, arm it again ... while a batch runs or is paused,
                  else at the user's next message.
```

A watcher run with `--stream` on T3 Code, the restart command it prints:

```text
before (f2035ac)  ... watch --after 1
after  (051ad38)  ... watch --after 1 --stream
```

```mermaid
flowchart LR
  rows["host_rows.py: HostRow.ways"] --> cli["chantier host, role briefs"]
  watch["hub/watch.py: Watch.stream"] --> cmd["hub/autostart.py: watch_command(streaming)"]
  cmd --> lines["restart lines carry --stream for a streaming watcher"]
```

## Blast radius

Grade: 2

The text of a host row, of the role briefs that print it, of several instruction cards and of the watcher's restart lines changes; the watcher's own lifetime and the record do not. A plain revert restores the previous behaviour.

## Autonomous decisions

- The size limits of two role briefs (the instructions a session receives at its start) are raised by 100 bytes each, so that Claude Code's row can keep the wording planned for its two changed lines: from 24400 to 24500 for the Chief of Staff (the session the user talks to) and from 22600 to 22700 for the Foreman (the session that runs a batch).
- The second of those lines says "at the monitor's expiry" where the planned wording said "at the monitor's end", so a watcher ended because another session took over is not armed again.
- Other instructions contradicted the new rows and now defer to them. The start rules that said "no flag added" or "as is" (the skill of the Chief of Staff; the card for switching to direct mode; the card for starting a Foreman, and the Foreman's wake card) now allow the flag the host row's way names. The restart rules after a watcher's end say the host row wins at an expiry or with no batch running or paused, and that a watcher ended because another session took over is never started again.
- The "then start again" lines of a streaming watcher (seat, key and refusal ends) carry `--stream` too, so every restart command it prints can be run as is.
- A `ways` entry that is not a list is refused like an unreadable way.
- Two existing test expectations changed: a streaming watcher now prints `--stream` whatever the host.

## Known gaps

- **UNVERIFIED:** neither the watcher under `Monitor`, nor its 30-minute expiry, nor the 30-minute scheduled task, nor its deletion was tried for real. What this description says an agent does on T3 Code or Claude Code is what the instructions say, only a 55-minute scheduled task was seen firing and restarting a watcher, and the row and both ways stay marked `untested`.
- `Monitor`'s expiry was seen with a probe only, on Windows, in T3 Code. It was not seen on macOS, Linux or Claude Code outside T3 Code.
- Two instructions still say to start the watcher at once whenever a command prints `watch: not running`, with no word of the rule for a time with no batch running or paused. They are the watcher's line card and the Chief of Staff's skill, left as they are because an expiry alone needs no command that prints that line.
- A way whose `means` is a single string instead of a list is not refused, as is already the case for a row. It would print one character per line, and tests hold the shipped files.
- The long end-to-end scenario was not run locally on Windows, by the maintainer's decision. A follow-up change owes that run, and the CI job that runs it on Ubuntu passed.

<details>
<summary>Details</summary>

## Changes

- `host_rows.py`: a row may hold `ways` (`HostWay`: tool, means, mark; tests hold the shipped ways to 1 to 4 lines of means), refused with file, row and way index when unreadable, and printed by `chantier host` and the briefs.
- `references/hosts/t3code.json`, row `run-watcher`: the choice of the way, the scheduled task, and the two ways. `references/hosts/claude-code.json`, same row: first and third lines.
- `hub/autostart.py` and `hub/watch.py`: a watcher run with `--stream` prints `--stream` in its restart commands; the first start line keeps its host's form.
- Cards: the watcher start rules (the cards for starting and waking a Foreman included), the restart rules at an expiry or an end and the 2-hour line (the host row wins), T3 Code's heartbeat, the batch close and the pause (delete your own watcher task).
- `README.md`, `docs/proofs/t3code.md`, `docs/proofs/claude-code.md`, and tests, the two raised brief size limits included.

## Human decisions

- With `Monitor`, the session arms it again at each expiry while the batch runs or waits for merges, a quiet period costing one wake every 30 minutes.
- On T3 Code, an agent with `Monitor` streams the watcher through it; an agent without it, one never tried included, keeps the background command that ends at each event.
- Other hosts do not change, but for the correction of Claude Code's row below.
- On T3 Code, every session that runs a watcher has the scheduled task, every 30 minutes, never beside its heartbeat; it is deleted when the batch closes (the Foreman deletes its own at its final report).
- With no batch running or paused: no scheduled task and no re-arm; the watcher starts at the user's next message, also for an agent without `Monitor` after its 2-hour end.
- The way is chosen by the tools the session has, and a tester adds one by a pull request, with no refactor and no local setting.
- `Monitor` on T3 Code is called proved only after a real trial there.
- Claude Code's "no timeout" is corrected here, with the same re-arm rule.
- The README says chantier fits Claude Code best, and what `Monitor` costs when nothing happens.

## Impacts

By its instructions, a T3 Code session with `Monitor` is woken by each event without restarting the watcher. While a batch runs or is paused, a T3 Code session that runs a watcher is also woken by the 30-minute scheduled task, which is never armed beside a heartbeat, and one with `Monitor` at each 30-minute expiry. On Claude Code, the instructions arm the watcher again at `Monitor`'s expiry only while a batch runs or is paused. The watcher's restart lines show `--stream` when it streams. No visual change.

## Test plan

- [x] New or changed tests at `051ad38`: host row ways and their refusals, the shipped T3 Code and Claude Code rows, the printed restart commands of a streaming and a plain watcher. The tests of the new behaviour fail on the previous code (`f2035ac`); the cases that guard unchanged behaviour (Claude Code's restart commands, T3 Code's first start line) and the two raised brief size limits pass there
- [x] Local gates at `051ad38` (Windows): `just check` (2970 passed, 19 skipped), `just eval-dry-run` (26 of 26 cases)
- [x] Evidence: `chantier host run-watcher` for T3 Code and Claude Code and real isolated watcher runs, before at `f2035ac`, after at `051ad38`
- [x] Review: approved at `051ad38`
- [x] Verified at `051ad38`
- [x] CI green at `051ad38`

## Internal references

CR-526 t3-watcher-through-monitor. Work files: `work/coder/r1.md`, `work/coder/r2.md`, `work/coder/r3.md`, `work/conflicts.md`, `work/verify.md`, `evidence/host-run-watcher.txt`.

</details>

