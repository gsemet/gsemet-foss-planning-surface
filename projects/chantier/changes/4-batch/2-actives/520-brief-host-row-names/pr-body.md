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
  - `release-end.md:3` and `:8` → `driver-hand-back`;
  - `lost-silent.md:5` → `driver-hand-back`, written without backticks because it sits inside the code span of a resume text.

## Known gaps

No row exists on either host for these pointers; they are not invented and not reworded:

- `chief-of-staff.md`: "A session ends by the host row `ending`" has no row;
- `trials.md`: the host row "Trial before the go" has no row;
- `foreman-start.md`: "give the host's "For you" block" has no row;
- `ticket-summary.md`: "the host's means to send one" (a file sent to the user) has no row.

The guard test keeps exactly these three phrases that it catches in its exemption list, each entry must still match a line, so the test fails once a gap is fixed.

- No real session has yet booted on the lighter brief and fetched a row with `host` at its moment.

<details>
<summary>Details</summary>

## Changes

- `commands/brief.py`: `_rows` keeps loading the host file and refusing a role's row that is not on the host; for a role of kind steering or driver it returns one line, `` `$CHANTIER host <capability>` prints one: <ids> `` in the host file's order; the other kinds print the rows as before; `board-griller` still prints `none`.
- `driver_prompt.py`: the `Steering:` line of a Driver's brief names `$CHANTIER host driver-hand-back`, in direct mode `$CHANTIER host driver-messages-steering-direct`.
- `commands/msg.py`: the `not delivered` text names `chantier host driver-messages-steering-direct`.
- `declare/brief.py`, `roles_data.py`, `AGENTS.md`: the wording of what `brief` prints.
- `skills/chantier/references/` (cards and help pages, 40 lines of about 35 files): the pointers; `concepts.md` words what the brief holds.
- Tests: `test_brief.py` reads the names line for the seven roles and checks that `chantier host` accepts every name on every host file; `test_brief_bytes.py` lowers the seven figures; `test_host_pointers.py` checks that every pointer names a capability on every host, and that no line says "host row", "host rows", "host's means", "host's row", "host's stop" or "host's reference" without a `$CHANTIER host` on the same line, but for the three exempt phrases.

## Human decisions

- The owner asked for these seven cleanup changes as one batch (steps 1 to 3 of the cards cleanup), and this is the step that stops the brief printing every host row.
- A worker keeps its row printed whole; a protective rule is put in its new place before the old one goes (here: a row stays reachable from the line of its moment).
- The version bump is not part of this change.

## Impacts

A steering session, a Griller and a Driver start on a brief about two thirds shorter (Chief of Staff and Foreman) and fetch a host row with one command when they need it. Workers see no change. No visual change.

## Test plan

- [ ] New or changed tests (they fail on the previous code): `test_brief.py`, `test_brief_bytes.py`, `test_host_pointers.py`
- [ ] Local gates at `<sha7>`: `just check`, `just eval-dry-run`
- [ ] Evidence: before at `fc52f44`, after at `<sha7>`: the brief-bytes figures, a names line, a worker's brief with `end-turn-background` whole
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

## Internal references

CR-520 brief-host-row-names (batch-33, a PR of the stack, above the one that joins the help pages). Work files in the CR folder: `work/investigator/investigation.md`, `work/r1.md`. The long gate is waived for this stack (validated by CR-546).

</details>
