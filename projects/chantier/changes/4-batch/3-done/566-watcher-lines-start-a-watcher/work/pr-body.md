## Summary

A session that is told its watcher is not running is meant to start it from that line. In a real evaluation run on T3 Code this failed twice: the line did not say that the project's seat must be taken first, so the watcher ended at once; and the Foreman (the session that steers a batch) got the line worded for the Chief of Staff (the session the user talks to), so its watcher ended as soon as it saw another session's seat.

## Deliverables

The `watch: not running` line now fits the session that reads it. The first case that matches wins:

```mermaid
flowchart TD
  A["command for a remote client, or a watcher already held"] -->|yes| N["no line"]
  A -->|no| F["Foreman of the batch?"]
  F -->|yes| FL["Foreman's line, whatever the seat"]
  F -->|no| K["session has no id?"]
  K -->|yes| CL["Chief of Staff's line"]
  K -->|no| S["read seat.json"]
  S -->|unreadable, or no transcript| U["seat cannot be told: repair or take it first"]
  S -->|no seat| T["take the seat first, then start"]
  S -->|this session's seat| CL
  S -->|another session's seat| N
```

The two new forms of the line:

```
watch: not running: for the Chief of Staff, take the seat first (<cli> seat take <session id>), then start in the background: <watch command>; after the user's no, at each user message: <pull command>
watch: not running: for the Chief of Staff, the seat cannot be told (<why>): repair or take it first (`help seat`), another session's only on the user's word, then start in the background: <watch command>; after the user's no, at each user message: <pull command>
```

`chantier foreman transcript` now records the session's own id whole, so the watcher recognises its Foreman:

| Session's own id | Value typed | Recorded |
| --- | --- | --- |
| `mcp:<uuid>` | `<uuid>` | `mcp:<uuid>` |
| `mcp:launch:<hex>` | `<hex>` | `mcp:launch:<hex>` |
| any id | the whole id | as typed |
| an unrelated or unknown id | any | as typed |

Choices made: one function still prints the line for every command; the exact-suffix match is anchored on a `:`; a `seat.json` that cannot be read never fails the command that prints the line.

## Blast radius

Grade: 2

The line is printed by several commands (`open`, `seat`, `status`, `next`, `take`, `order qa`, the switch of steering). A plain `git revert` restores the previous behaviour; no stored format changes.

## Autonomous decisions

- A record that already holds the bare id is left as it is when the same value is given again: correcting it would hit the "already run by" refusal.
- The project's rules say the line also goes to a run with no session id, which keeps what it printed before.
- The new tests of the seat cases are in a test file of their own, so that no file grows too long.
- With no seat recorded, every session but the Foreman reads the "take the seat first" line, a backlog or implementation session too: the CLI cannot tell which session will be the Chief of Staff.
- When the seat cannot be told, the line gives no command that takes it: another session may hold it, so only the user's word allows that.
- The evaluation audit also finds a claim typed with the bare id, so that a run that types it is still read right.
- A reload with a free or untold seat only reports it: a reload takes no seat and starts no watcher.

## Known gaps

- Not proved: that a real T3 Code Foreman keeps its watcher running. Only a real run shows it.
- The full end-to-end scenario was not run on Windows for this change, only its `direct` and `surface-board` units: the pipeline's Linux job is its long gate, and the Windows run belongs to the top change of the pull request stack.
- The card of the switch to direct mode still says to start the printed command as it is, and does not say to take the seat first when the line asks for it. It was left because the change's file list does not include it; one clause there would close it.
- The "seat cannot be told" line points to `help seat`, whose text says nothing about repairing `seat.json`; the repair words are in the watcher help topic only. One sentence in the seat topic would close it.
- A recorded Foreman id that is wrong in another way than a missing prefix is neither corrected nor warned about; such a session gets no line while another session holds the seat.
- The surface writer's failure line still points at the command of the `watch: not running` line, which a session facing another session's seat no longer prints. It was left as outside this change.
- No test asserts the printed line when no host is told; a test with no session id covers that case on one host only.
- The help topic for a Foreman's start says the line is followed also after a batch opened paused, but an `open` with no change request prints no such line; `status` does. Unchanged here.

<details>
<summary>Details</summary>

## Changes

- `hub/autostart.py`, `not_running_line`: reads the seat with the watcher's own seat rule; two new line forms.
- `commands/seat.py`, `foreman transcript`: records the session's own id whole when it ends with `:` followed by the value given.
- `evals/kit/audit.py`, `claim_call`: finds a claim typed with the part after a `:` of the recorded id.
- Cards: the Chief of Staff skill, the Foreman card, and the reload, watcher, watcher-lines and Foreman-start help topics.
- `AGENTS.md`, the scenario's direct-mode check and its README, and docstrings.
- Tests: new `test_watcher_line_seat.py`, a case in `test_eval_audit_readers.py`, and `test_watcher_autostart.py` adjusted to the seat rule.

## Human decisions

- The scope is the two watcher failures of that run.
- The printed line fits the session that reads it; a session that needs no watcher of its own is not told to start one; the first turn names the seat before the watcher.
- Who may hold the seat, and when a watcher ends, do not change.

## Impacts

With no seat, the line says to take it first. With another session's seat, a session that is not the Foreman gets no line. At a reload, a free or untold seat is only reported. A Foreman that types its bare id is recorded with its whole id. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code) at `708831c` (carried from `ef8263c`): in the three test files of this change, 14 fail and 77 pass with the source of the base, 91 pass with this change
- [x] Local gates at `708831c` (carried from `ef8263c`), Windows only: `just check` (3702 passed, 39 skipped), `just eval-dry-run` (34 of 34); the scenario units `direct` (106 of 106) and `surface-board` (395 of 395), run on the same patch before the branch was rebased
- [x] Evidence at `708831c` (carried from `ef8263c`): before with the source of the base, after with this change; each case of the table above run through the command line against throwaway projects, with made-up session ids
- [x] Review: approved at `708831c` (carried from `42f623d`)
- [x] Verified at `708831c` (carried from `ef8263c`)
- [x] CI green at `708831c`: the five checks (`just check` on Linux, macOS and Windows, `just scenario` and `just eval-dry-run` on Linux)

## Internal references

CR-566 watcher-lines-start-a-watcher

</details>
