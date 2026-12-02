## Summary

When a stack batch has a stack due and the steering session does not take it, nobody saw it: in one batch the stack stood due for almost six hours while fifteen PRs turned ready. The `status` line for an overdue stack only helps whoever runs `status`. This change makes the Chief of Staff's watcher tell it: 30 minutes after a stack fell due with no `take stack` made, the watcher wakes the Chief of Staff once for those PRs, with the same `stack overdue` words `status` prints. The Chief of Staff then tells the Foreman (or takes the stack itself in direct mode) and asks the owner nothing.

## Deliverables

What the Chief of Staff's watcher prints, in a stack batch, when a stack is overdue:

| Situation | Before | After |
|---|---|---|
| a stack due for under 30 minutes | nothing | nothing |
| a stack due for 30 minutes, Foreman mode | only in `status` | `watch: stack overdue: <crs> (<PRs>) ready since <HH:MM>; for the Chief of Staff: tell the Foreman that a `take stack` is due; ask the owner nothing` |
| the same, direct mode | only in `status` | the same line, ending `take it yourself (`take stack --epoch <n>`); ask the owner nothing` |
| a CR joins the overdue ones | nothing | one more line naming every overdue CR; a CR already told is never the reason for a line |
| the Foreman's watcher, a stack driver recorded, a paused or parallel batch | nothing | nothing |

```mermaid
flowchart LR
    watch["hub/watch.py: poll, _told"] --> look["hub/watch_stack.py: Look.read, take"]
    look --> upkeep["stack_upkeep.py: overdue, overdue_words"]
    upkeep --> status["status: same words"]
    look --> lines["hub/watch_lines.py: STACK_OVERDUE and tails"]
```

Impactful choices:
- the line is held in memory and told once per CR and per watcher run; nothing is recorded in a batch and no journal line is added;
- only the Chief of Staff's watcher looks (the Foreman's never does); the look is the watcher's existing 10 s batch read;
- the wording is one function (`overdue_words`), shared by `status` and the watcher.

## Blast radius

Grade: 1

A new line told by the Chief of Staff's watcher and the records it reads; nothing is written. The one shared piece is the moved batch-in-flight read of `hub/watch.py` (now `Look` in `hub/watch_stack.py`), pinned by the existing idle-end tests. A plain `git revert` restores the previous watcher.

## Autonomous decisions

- The stack-overdue words were built inline in `status_lines`; they now live in `stack_upkeep.overdue_words` so `status` and the watcher print the same text.
- The notification topic is `watcher-events.md` at this base (the `-p2` page set is joined), so the bullet went there; it has no `What it tells:` line, so the list entry the plan named has no home and the bullet alone carries the rule.

## Known gaps

- A restarted watcher may tell the same overdue CRs once more (the told set is in memory).
- A CR told as overdue, then stacked or taken and due again in the same run, is not told again; `status` still shows it.
- The wake needs a watcher: a host with none, or a board started with `--forge-always` and no watcher, gets the `status` line only.
- The long gate ran on Windows only; Linux and macOS are covered by CI alone.
- The first local long-gate run failed on one check of the scenario's `gates` unit (a cancel moves the CR's folder while the gate writes its final log line: `FileNotFoundError` in `commands/gate.py`), in code this change does not touch; the rerun at the same head passed, and CI's scenario was green. It is a race for the Chief of Staff to file.
- The 30 minutes use the record's timestamps and the machine's clock.
- A stack taken on the forge side and not yet recorded is still named overdue until `take stack` records it.

<details>
<summary>Details</summary>

## Changes

- `hub/watch_stack.py` (new): `Look`: the batch in flight (moved from `Watch._flight`/`_idle`), and, for the Chief of Staff's watcher, the overdue look.
- `hub/watch.py`: `Look` in place of the three flight fields; a held line counts as a line that wakes; `_told` tells it.
- `hub/watch_lines.py`: `STACK_OVERDUE`, `OVERDUE_FOREMAN`, `OVERDUE_DIRECT`.
- `stack_upkeep.py`: `overdue_words`.
- Docstrings and `watch` help; `AGENTS.md` (the watcher clause); topics `watcher-events`, `watcher`.
- `tests/test_watch_stack.py`, `scenario/run_scenario.py` (section 16d) and its README.

## Human decisions

- The wake is told by the Chief of Staff's watcher, once per CR and run, 30 minutes after the stack fell due.
- The Chief of Staff tells the Foreman, or takes the stack in direct mode; nothing goes to the owner.
- Nothing is recorded: no journal line, the hub is untouched.

## Impacts

The Chief of Staff's watcher prints one new line type. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_watch_stack.py` (new), `test_watch_stream.py` unchanged, the scenario's watcher section 16d
- [x] Local gates at `8f063e4`: `just check` pass (3510 passed, 39 skipped); `just eval-dry-run` pass (31 of 31)
- [x] Evidence at `8f063e4`: the watcher run against a real board on a stack batch with two ready CRs and `t` backdated: at 31 minutes one `stack overdue` line in the first block, none in the second, the plain form the same; at 29 minutes none; the Foreman's watcher none; direct mode ends with the direct tail; `status` prints the same words; `events.jsonl`, `forge-journal.jsonl` and `batch.json` byte for byte unchanged (`work/verify.md`)
- [x] Review: approved at `8a74b97` (the round's worktree, committed as `b3eb387`, rebased as `8f063e4`)
- [x] Verified at `8f063e4`; the local long gate `scenario` passed at `8f063e4` on Windows
- [x] CI green at `8f063e4`: `just check` on ubuntu, macOS and Windows, `just eval-dry-run` and `just scenario` on ubuntu

## Internal references

CR-554 stack-overdue-wake; follows CR-553 stack-upkeep.

</details>
