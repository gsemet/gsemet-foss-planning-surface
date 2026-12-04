## Summary

A session boots on less text. `chantier brief` used to print the whole text of every host row (53 rows, about 18 KB of the 26 KB brief of the Chief of Staff and of the 24 KB brief of the Foreman). Now the brief of a steering session, of the Griller and of a Driver names its host rows on one line, and `chantier host <capability>` prints one row when its moment comes. A worker's brief still prints its one row whole. Every card, help page or CLI line whose moment a host row describes now names the command that prints that row, so a row that protects the user can still be reached from the line of its moment.

## Deliverables

What a session's brief holds for its host rows, before and after (claude host):

```text
before:  === host rows: claude
         start-foreman: Start a Foreman session (proved)
           <means, one or more lines>
         ...                      (53 rows, whole)

after:   === host rows: claude
         `$CHANTIER host <capability>` prints one: start-foreman, own-session-id, set-own-title, ...
```

```mermaid
flowchart LR
  roles["roles.yaml: kind and rows"] --> brief["brief._rows"]
  hosts["references/hosts/*.json"] --> brief
  brief -->|steering, driver| names["one line of capability ids"]
  brief -->|worker, review step, critic| whole["the rows' text, as before"]
  names --> moment["a card line: $CHANTIER host cap"]
  moment --> host["chantier host cap prints the row"]
  hosts --> host
```

The size of each brief (bytes of the brief file on the claude host; the figure is the test's ceiling, rounded up to the next 100):

| role | kind | before | after | figure |
|---|---|---|---|---|
| chief-of-staff | steering | 25,901 | 8,696 | 26,000 → 8,700 |
| foreman | steering | 23,839 | 6,663 | 23,900 → 6,700 |
| griller | steering | 6,446 | 5,036 | 6,500 → 5,100 |
| cr-driver | driver | 11,170 | 8,164 | 11,200 → 8,200 |
| release-driver | driver | 10,571 | 7,534 | 10,600 → 7,600 |
| stack-driver | driver | 10,385 | 7,348 | 10,400 → 7,400 |
| qa-driver | driver | 6,300 | 3,263 | 6,300 → 3,300 |

The workers', review step's and critics' briefs do not change (coder 4,018, conflict-resolver 3,950, debugger 3,696, inspector 4,445, investigator 3,901, verifier 5,497, spec-writer 3,026, spec-critic 2,838, board-griller 2,837, retro-critic 2,738, demo-explorer 2,864 bytes, as before).

Choices:

- `chantier host` and the host files do not change: `host` filters no row by role, so a card can point any role at any capability.
- The header `=== host rows: <host>` stays, so the scenario, the eval kit's dry run and the tests that split a brief on it keep working.
- A pointer is added next to the words of its moment and nothing else in the line changes; where a line names several capabilities, only the first carries `$CHANTIER host`, the rest follow as bare ids.
- A pointer that quotes a protected sentence goes after the quoted words, so the quote stays true.

## Blast radius

Grade: 1

The change is the text of a brief section, one line of a Driver's prompt, one refusal text and added pointers in cards. A plain `git revert` restores the earlier briefs. Nothing is written outside the briefs, and `host` and the host files are untouched.

## Autonomous decisions

- The guard test of the pointers is in its own file (`tests/test_host_pointers.py`), not in `test_brief.py` as the specification suggests: the structure test that caps test files at 400 lines refuses `test_brief.py` with it, and `test_host_rows.py` is kept unedited.
- The "host row" guard and the new `host` test load every host file (claude, copilot and T3 Code), not two: the three files hold the same 53 capability ids.
- `griller-worktree.md` names `griller-in-worktree, message-chief` (a row of its own describes that moment).
- Lines that the specification's tables miss, treated by the same rule (the specification asks for them to be listed here):
  - `allow-rules-more.md:5` → `allow-rules`;
  - `direct-mode-switch.md:11`, `foreman-start.md:6`, `wakes.md:5`, `watcher-lines.md:3` and `:4`, `host-heartbeat-t3code.md:11` → `run-watcher`;
  - `session-start.md:3` → `move-session`;
  - `seat.md:8` → `list-sessions`;
  - `retro.md:3` → `run-watcher` after `heartbeat`;
  - `grill-critic.md:5` → `model-at-start`;
  - `grill-series.md:6` → `ask-questions`;
  - `release-end.md:3` and `:8` → `driver-hand-back`;
  - `lost-silent.md:5` → `driver-hand-back`, written without backticks because it sits inside the code span of a resume text.

## Known gaps

- The Chief of Staff's pointer "A session ends by the host row `ending`" (`chief-of-staff.md:37`) names no capability, because no row exists on either host for it; it is not invented and not reworded.
- The host row "Trial before the go" (`trials.md:3`) names no capability, because no row exists on either host for it; it is not invented and not reworded.
- The host's "For you" block (`foreman-start.md:5`) names no capability, because no row exists on either host for it; the same line's "Start the session as the host row says" now names `start-foreman`.
- "The host's means to send one" (`ticket-summary.md:11`, a file sent to the user) names no capability, because no row exists on either host for it. The guard test keeps exactly the three of these four phrases that it catches in its exemption list, each entry must still match a line, so the test fails once a gap is fixed.
- The Chief of Staff's brief has little room under its 9,000-byte bound: it is 8,696 bytes by the test's measure (each file path counted as one byte) and about 8,976 with this project's real paths, so a longer pointer in that card needs a check.
- No real session has yet booted on the lighter brief and fetched a row with `host` at its moment; that waits for the next batch run.

<details>
<summary>Details</summary>

## Changes

- `commands/brief.py`: `_rows` keeps loading the host file and refusing a role's row that is not on the host; for a role of kind steering or driver it returns one line, `` `$CHANTIER host <capability>` prints one: <ids> `` in the host file's order; the other kinds print the rows as before; `board-griller` still prints `none`.
- `driver_prompt.py`: the `Steering:` line of a Driver's brief names `$CHANTIER host driver-hand-back`, in direct mode `$CHANTIER host driver-messages-steering-direct`.
- `commands/msg.py`: the `not delivered` text names `chantier host driver-messages-steering-direct`.
- `declare/brief.py`, `roles_data.py`, `AGENTS.md`: the wording of what `brief` prints.
- `skills/chantier/references/` (cards and help pages, 58 lines of 38 files): the pointers; `concepts.md:84` words what the brief holds. Each line that got a pointer, with the capability it names (the page and line at this head):
  - role cards: `chief-of-staff.md:3` → `ask-questions`, `start-foreman`, `run-board`, `run-watcher`; `chief-of-staff.md:14` → `stop-session`; `chief-of-staff.md:22` → `start-driver`, `start-spec-writer`, `start-spec-critic`, `start-retro-critic`; `chief-of-staff.md:35` → `own-session-id`; `foreman.md:6` → `set-own-title`; `foreman.md:8` → `own-session-id`; `foreman.md:9` and `:17` → `message-chief`; `foreman.md:10` → `compact`; `foreman.md:13` → `start-driver`, `model-at-start`; `foreman.md:16` → `heartbeat`, `run-watcher`, `stop-own-background-task`; `griller-skill.md:5` → `start-spec-writer`, `start-spec-critic`; `griller-skill.md:10` → `ask-questions`; `griller-skill.md:29` → `message-chief`; `cr-driver.md:5` → `write-guard`;
  - other pages: `concepts.md:75` → `start-driver`, `start-generic-agent`; `concepts.md:78` → `start-generic-agent`; `sync-checkout.md:15` → `stop-own-background-task`; `allow-rules.md:3` and `:4` → `allow-rules`; `batch-pause.md:5` → `heartbeat`; `batch-plan-mode.md:11` → `start-foreman`; `board.md:4` and `board-restart.md:4` → `run-board`; `config.md:6` → `session-skills-tools`; `cr-workers.md:5` → `start-driver`, `start-generic-agent`; `direct-mode-back.md:4` → `stop-driver`; `direct-mode-epoch.md:3` → `heartbeat`; `direct-mode-switch.md:4` → `own-session-id`; `direct-mode-switch.md:8` → `stop-session`; `foreman-start.md:5` → `start-foreman`; `griller-worktree.md:4` → `griller-in-worktree`, `message-chief`; `handback-refused.md:3` and `steering-messages.md:10` → `driver-hand-back`, in direct mode `driver-messages-steering-direct`; `handover.md:4` → `stop-driver`, `heartbeat`; `lost-driver.md:5` → `stop-woken-driver`; `order-verbs.md:3` → `message-session`; `retro.md:3` → `heartbeat`, `run-watcher`; `titles.md:3` → `set-own-title`; `trials.md:8` → `auto-mode`; `wakes.md:3` → `heartbeat`; `watcher-pull.md:3` and `watcher.md:6` → `run-watcher`.
- Tests: `test_brief.py` reads the names line for the seven roles and checks that `chantier host` accepts every name on every host file; `test_brief_bytes.py` lowers the seven figures; `test_host_pointers.py` checks that every pointer names a capability on every host, and that no line says "host row", "host rows", "host's means", "host's row", "host's stop" or "host's reference" without a `$CHANTIER host` on the same line, but for the three exempt phrases.

## Human decisions

- The owner asked for these seven cleanup changes as one batch (steps 1 to 3 of the cards cleanup), and this is the step that stops the brief printing every host row.
- A worker keeps its row printed whole; a protective rule is put in its new place before the old one goes (here: a row stays reachable from the line of its moment).
- The version bump is not part of this change.

## Impacts

A steering session, a Griller and a Driver start on a brief much shorter (the Chief of Staff's from 26 KB to 8.7 KB, the Foreman's from 24 KB to 6.7 KB) and fetch a host row with one command when they need it. Workers see no change. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_brief.py`, `test_brief_bytes.py`, `test_host_pointers.py`
- [x] Local gates at `f95efe1`: `just check` (3104 passed, 39 skipped), `just eval-dry-run` (26 of 26 cases as expected)
- [x] Evidence: before at `fc52f44`, after at `f95efe1`: the brief-bytes figures (table above, `brief-bytes role=… bytes=…` lines of `test_brief_bytes.py`: the 7 steering and Driver roles lowered, the 11 others identical)
- [x] Review: approved at `f95efe1` (carried from `fc52f44`: the reviewed diff, rebased clean onto the new base)
- [x] Verified at `f95efe1`
- [x] CI green at `f95efe1`: `just check` on ubuntu, macOS and Windows, `just scenario` and `just eval-dry-run` on ubuntu, all pass

## Internal references

CR-520 brief-host-row-names (batch-33, a PR of the stack, above the one that joins the help pages). Work files in the CR folder: `work/investigator/investigation.md`, `work/r1.md`. The long gate is waived for this stack (validated by CR-548).

</details>
