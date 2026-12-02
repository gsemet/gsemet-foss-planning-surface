# CR-521 verification

Head: 6a1820effd17bbe78d726b4efca04f1fb5dd2f31

All claims judged at 6a1820e (`git rev-parse HEAD` in the worktree). The CLI was run from the
worktree's own code (`uv run --no-sync --project <worktree> chantier ...`, `chantier.__file__` under
the worktree), NO_COLOR unset. Output files are in `work/verifier/evidence/`. The scratch project
(`work/scratch/p`, its own git repository, in-project planning folder) is removed.

## 1. `chantier --help` (6a1820e)

Command: `chantier --help` -> `evidence/help-root.txt`, exit 0.
- Usage line holds `<command> ...` (no brace). `positional arguments: <command>`.
- Group titles at lines 24, 50, 66, 101, 138, 178: session, backlog, batch, steering, unit, board, in
  that order; then `old names, still accepted:` at line 233.
- Commands per group read back from the output:
  - session: preflight init seat rules playbook host help brief access
  - backlog: file triage summary validate
  - batch: open order status asks cost retro close cancel
  - steering: foreman next judge conflicts agents msg stack forge-stack pause
  - unit: take round note phase gate push ship verdict handback handoff lease wait release
  - board: board serve/webui/live/login/logout/watch, sync, journal
  These equal the specification's table.
- The old-names block lists the twelve, one line each with its new spelling (`abandon <item>  = triage <item> --abandon` ... `watch  = board watch`).
- Compared with the PR body's pasted block (`diff` after stripping CR): identical (`ROOT-SAME`).

## 2. `help --for` (6a1820e)

- `chantier help --for cr-driver` first line: `commands: take, round, note, phase, gate, push, ship, handback, handoff, lease, wait, msg, next, host, help`, then the topic lines. Identical to the PR body's block (`CRD-SAME`).
- `chantier help --for chief-of-staff` first line `commands: init, playbook, brief, open, order, status, asks, note, triage, close, cancel, foreman, next, msg, host, help`, then topics. Identical to the PR body's block (`COS-SAME`).
- `chantier help --for board-griller`:
  ```
  commands: summary, access, rules
  no topic for board-griller; help lists them all
  ```
  exit 0 (`evidence/help-for.txt`).

## 3. The twelve pairs (6a1820e)

Run on a scratch project (in-project `.agents/changes`), each old and new form, both exit codes and output compared:
- `abandon item-one` / `triage item-two --abandon`: both `abandoned .agents/changes/6-trash/<stamp>-<item>`, exit 0.
- `restore <trash folder>` / `triage <trash folder> --restore [--slug item-deux]`: both `restored .agents/changes/1-inbox/<name>`, exit 0.
- `triage item-one --abandon --priority P1` refused with usage, exit 2 (`argument --abandon: runs abandon: spell it whole ...`).
- `interests` / `journal interests`: both `interests of p: 0 (nothing awaited)`; `--json`: both the same JSON. exit 0.
- `inbox`, `inbox --read all` / `msg --read`, `msg --read all`: the same refusal, exit 2 (the inbox's own `--epoch <n>` refusal, which keeps the old name by the specification).
- `park CR-1` / `order park CR-1`: the same refusal, exit 2.
- `log CR-1` / `handoff CR-1 --log`: both `error: no batch holds CR-1`, exit 1.
- `--epoch 3 inbox` / `--epoch 3 msg --read`: both `no running batch: ...`, exit 2. `--epoch 3 park CR-1` / `--epoch 3 order park CR-1`: both `no batch holds CR-1`, exit 1.
- The six server commands: `<name> --help` and `board <name> --help` for serve, webui, live, login, logout, watch: all twelve exit 0 and print their usage; no server started (no `chantier/server.json` in the scratch repository).
- `chantier board` -> `usage: chantier board [-h] {serve,webui,live,login,logout,watch} ...` and `the following arguments are required: ...`, exit 2.
- `chantier board --seat x` -> the same usage, `invalid choice: 'x'`, exit 2; no server started. (`board --port 0` the same.)
- Parser read: `normalize` then `_parser().parse_args` gives `cmd` = abandon, restore, park, inbox, interests, log, serve, watch, login for the new spellings (board serve -> serve, board watch -> watch, triage x --abandon -> abandon, msg --read -> inbox, order park -> park, journal interests -> interests, handoff --log -> log).

## 4. A new spelling is recorded and refused under the old name (6a1820e)

`cli_run.judge` on each argv (`evidence/judge.txt`):
- `board serve` -> `('serve', 'cli.run: serve does not run through the server')`, same as `serve`; likewise webui, live, login, logout, watch (each by its old name's text).
- `journal interests` -> `('interests', None)`; `triage x --abandon` -> `('abandon', None)`; `--epoch 3 msg --read` -> `('inbox', None)`; `order park CR-1` -> `('park', None)`; `handoff CR-1 --log` -> `('log', None)`: accepted, as their old names.
- `board` alone -> `cli.run: the following arguments are required: {serve,webui,live,login,logout,watch}`.
- `clients/remote.py` `forward` returns None when `args.cmd in NEVER_REMOTE` (line 204); the parser gives `cmd` = the old name for each `board <action>`, and `NEVER_REMOTE` holds serve, webui, live, login, logout, watch (read from `remote_wire`). `test_the_servers_six_never_run_through_a_profile_or_the_server` asserts `remote.forward(...) is None` for the six.

## 5. Tests (6a1820e)

All six files exist; run together (NO_COLOR unset): `pytest test_command_folds.py test_roles_data.py test_help_topics.py test_command_names.py test_near_misses.py test_serve_webui.py` -> `141 passed in 35.41s` (`evidence/pytest-six.txt`). Read back against the Evidence section: the twelve pairs and `--epoch` for park and inbox (`PAIRS`), old names run alike, the six `--help` and refused-through-profile/judge tests, board alone and `board --seat`, the group test (every command in one group or the old names, titles in order), `commands` per role parsed by the real parser and each `$CHANTIER <cmd>` in a card in the role's list, the two missing/empty `commands` cases, `help --for` first line and the board-griller case, `test_board_with_no_action_is_refused_with_its_usage`, `test_the_server_reads_the_same_forms_as_the_cli` extended with the seven new spellings and `--epoch 3 msg --read`, and `test_command_names.py` narrowed (new spellings pass).
Also: `just roles` -> `roles: 18 roles, 15 wrappers on 2 hosts agree`, exit 0.
CI at the head (`gh pr checks 517`): just check macos/ubuntu/windows pass, eval-dry-run (ubuntu) pass, scenario (ubuntu) pass. Gate: waived by order O-11 (stack), none run here.

## 6. The PR body's claims (6a1820e)

- Changes: `near_misses.py` (FOLDS, rewrite before parsing, epoch move kept), `commands/registry.py` (GROUPS, OLD_NAMES, epilog helpers), `declare/board.py` (six actions are the old modules' own `register`), `cli.py` (grouped root help), `roles.yaml` + `roles_data.py` (required non-empty `commands`, `Role.commands`), `commands/help.py` (prints it first), tests: all present in `git diff HEAD~1 --stat` and read in the diff.
- Impacts "no command line the CLI prints is different": the diff changes only help texts, the root help and the new fold's own refusal (`runs <old>: spell it whole ...`, new code); the refusal and `next:` texts shown above are the old names' (e.g. `inbox --epoch <n>` printed for `msg --read`).
- Autonomous decisions: chief-of-staff list holds `asks` and `host`, griller list holds `host` (`roles.yaml`); `triage x --aband` and `handoff --lo` refused with usage (test and parser: exit 2).
- Known gaps: no card, topic, host row or printed line uses the new spellings (the diff touches none); `just test` not timed (stated).
- Blast radius, Human decisions: consistent with the diff.
- Note, not a failed claim: the specification's chief-of-staff row has no `asks` or `host`; the PR discloses it as an autonomous decision and the new test requires the card's commands in the list.
- Note: `test_each_command_a_role_card_runs_is_in_its_list` also accepts the bare first word of a fold's new spelling (e.g. `msg` for `msg --read`), a little looser than "by its new spelling"; the shipped lists are exact.
- The PR's Test plan still shows `[ ] Verified at 6a1820e` and `[ ] CI green` unchecked: to tick after this verdict (CI is green above).

NO failed claim.

VERIFIED
