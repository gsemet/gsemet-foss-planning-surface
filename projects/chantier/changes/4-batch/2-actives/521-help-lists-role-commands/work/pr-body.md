## Summary

`chantier --help` printed one brace of 57 command names, and a role had no way to see which of them it runs. The help now groups the commands in six named groups, and `chantier help --for <role>` starts with the role's own commands. Twelve commands that were a second name for the same code get one new, grouped spelling (`board watch`, `triage --abandon`, ...); every old name still runs exactly as before.

## Deliverables

`chantier --help`, at the head: a `<command>` placeholder, then six groups (session, backlog, batch, steering, unit, board), then the old names with their new spelling:

```text
old names, still accepted:
  abandon <item>             = triage <item> --abandon
  restore <item> [--slug S]  = triage <item> --restore [--slug S]
  park <cr>                  = order park <cr>
  inbox [--read SEQ|all]     = msg --read [SEQ|all]
  interests                  = journal interests
  log <cr>                   = handoff <cr> --log
  serve                      = board serve
  webui                      = board webui
  live                       = board live
  login                      = board login
  logout                     = board logout
  watch                      = board watch
```

`chantier help --for <role>` lists the role's commands before its topics (full outputs for `cr-driver` and `chief-of-staff` in the Test plan):

```text
$ chantier help --for cr-driver
commands: take, round, note, phase, gate, push, ship, handback, handoff, lease, wait, msg, next, host, help
session-shell: a shell call that chains, ...
```

| the old name still runs | its new spelling |
|---|---|
| `abandon`, `restore` | `triage --abandon`, `triage --restore` |
| `park` | `order park` |
| `inbox` | `msg --read` |
| `interests` | `journal interests` |
| `log` | `handoff --log` |
| `serve`, `webui`, `live`, `login`, `logout`, `watch` | `board serve`, `board webui`, `board live`, `board login`, `board logout`, `board watch` |

Choices: a new spelling is rewritten to its old command before parsing, so it runs the old handler with the same arguments and is recorded, refused and forwarded under the old name (the six server commands stay refused through a profile and the board's command runner); the groups and the old-names block live in one constant, and a test holds that every command the parser accepts is in exactly one of them; each role's command list is data in `roles.yaml`, checked against what its card names.

## Blast radius

Grade: 1. The old names and every printed line are untouched; the change adds spellings, a help layout and a data field. A `git revert` restores the previous help.

## Autonomous decisions

- The chief-of-staff list also holds `asks` and `host`, and the griller list `host`: their cards run those commands, and the new test requires every command a card names.
- A fold flag mixed with other choices, or abbreviated (`triage x --aband`), is refused with the usage instead of guessed.

## Known gaps

- No card, topic, host row or printed line uses the new spellings yet; they keep the old names, which still run (a later step).
- `just test` was not timed against its budget on this machine (the full suite took 221 to 604 s under load).

<details>
<summary>Details</summary>

## Changes

- `near_misses.py`: the twelve folds, rewritten before parsing (the epoch move still applies); `commands/registry.py`: the six groups, the old-names block and the epilog lines; `declare/board.py`: `board` with six actions that are the real parsers of the old commands; `cli.py`: the grouped root help.
- `roles.yaml` and `roles_data.py`: a required non-empty `commands` list per role; `commands/help.py`: `help --for` prints it first.
- Tests: a parametrized fold test over the twelve pairs, the group test, the roles' command lists against their cards, the help lines, and the narrowed `chantier board` rule.

## Human decisions

- Only the folds that are a second name for the same code are in this step; `access`, `phase` and new commands wait for later steps.
- `msg --read` with no value lists unread messages and `msg --read SEQ|all` marks them read; `access` is listed with the session commands, `phase` and `release` with the unit commands.
- `help --for` lists a fold by its new spelling while the cards keep the old names.

## Impacts

Developers and agents see grouped help and a per-role command line. Nothing else changes: no command line the CLI prints is different.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates at `<sha7>`: `just check`, `just roles`
- [ ] Evidence: `chantier --help`, `help --for cr-driver`, `help --for chief-of-staff` at `<sha7>`
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

## Internal references

CR-521 group-chantier-help-and-list-each-role-s (help-lists-role-commands), batch-33; work files in the CR folder: `work/help-root.txt`, `work/help-cr-driver.txt`, `work/help-cos.txt`, `work/coder/r1.md`.

</details>
