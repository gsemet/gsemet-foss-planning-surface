# CR-610 verification

Head: 9f4b26115f314f12b63e25e30d7ac29fdcc90bd0

PR https://github.com/gsemet/chantier/pull/627 (head the same, `gh pr view 627 --json headRefOid`),
draft, base `chantier/batch-35/cr-607-say-a-long-gate-is-owed-until-it-has-rea` (`391df3e7`).
Judged again after the restack `76f91c22..9f4b2611` onto CR-607's branch.

The CR's patch is unchanged: `git show <sha> | git patch-id --verbatim` gives
`fc381ea17e4b232b0cf6accc3c1d3b55df017833` for both `76f91c22` and `9f4b2611`; `git range-diff
232d91e5..76f91c22 391df3e7..9f4b2611` -> `=`. The base moved (`232d91e5..391df3e7`) and touches
`commands/access.py`, `tests/test_help_topics.py`, the scenario and the lease code, so the real
flow and the tests were run again. It touches nothing under `writer/`, `store/`,
`commands/intake.py`, `commands/summary.py`, `declare/` or the Griller's card and topic.

Real flow on this Windows machine, on a new scratch planning surface with its own `git init`, bare
remote and `CHANTIER_CONFIG_HOME`; no server had run on it before claim 1. Transcripts:
`verifier/evidence/local-no-server.log` and `server-later.log`; pairs: `before-after.md`. The
scratch project was removed at the end. `CH` is `chantier --project <scratch>/s/projects/demo`, run
from the head's source.

## 1. No server: the flagged writes work and say `not published` (spec area 2; examples 1, 2, 4)

SHA `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`.

- `CH file "Idea one"` -> exit 2, `error: file: the surface's writer is not running: nothing
  written; ...; an isolated Griller: add `--unpublished` (`help griller-offline`)`; nothing written.
- `CH file "Idea one" --unpublished` -> exit 0, `filed projects/demo/changes/1-inbox/idea-one`,
  `writer: not running: written on this machine, not published; a surface server started later
  publishes it`. `02-answers.md` then written by hand into the folder.
- `CH summary set <inbox> --title .. --summary ..` -> exit 2, files unchanged; with `--unpublished`
  -> exit 0 and the `not published` line.
- `triage --priority P1`, `triage --priority P2`, `summary set` on the P2 folder, `triage --inbox`,
  each `--unpublished` -> exit 0 with the line.
- `CH seat` -> `writer: not running: writes to the surface are refused (but the inbox's and the
  backlog's, written with `--unpublished`, kept on this machine unpublished; for an isolated
  Griller: `help griller-offline`); ...`.
- `CH access` -> `write: refused: ...` then `write: inbox and backlog: allowed with --unpublished,
  kept on this machine, not published`.
- Before (base `391df3e`): `file` refused; `file --unpublished` -> `unrecognized arguments:
  --unpublished`; `access` names no exception.
- `git rev-parse HEAD` in the surface and `main` in the remote are still the first commit; the
  items are untracked and readable (`git status --porcelain --untracked-files=all`).

## 2. No server: every other write stays refused, nothing written

SHA `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`.

- `CH triage <P1> --ready --unpublished`, `CH triage <P1> --done --note answered --unpublished`,
  `CH models set coder anthropic/claude-sonnet-5-5 --host claude` -> exit 2, file hashes under
  `projects/` unchanged, output equal character for character to the base's (`391df3e`) without the
  flag.
- `models set --unpublished`, `triage --running-batch --unpublished` (no open batch), `triage
  --abandon --unpublished` -> exit 2, files unchanged.
- On a `3-ready` CR after the server stopped: `triage --inbox`, `triage --priority P1`, `summary
  set`, each `--unpublished` -> exit 2, `nothing written`, files unchanged.

## 3. A server started later publishes the same files, once

SHA `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`.

- `CH serve --ui none --host 127.0.0.1 --port 0 --stop-idle`, a host background task, PID 20224.
- My scratch surface was built with `init` and `push`, so `origin/HEAD` was unset and the writer
  showed `blocked`, `not-a-branch`, `run `git remote set-head origin -a``. I ran that command (a
  setup fault of mine, not the CR's); the writer then published.
- `git --git-dir <scratch>/r.git log --name-status 99beba3..main` -> one commit `431750d chantier:
  demo: 6 files`, adding `2-backlog/P1/idea-one/{intake/request.md,02-answers.md,summary.json}`,
  each once; one `idea-one` folder; `git show main:.../02-answers.md` holds "Answer recorded with
  no server."
- Live writer: `file --unpublished`, `summary set` with and without the flag, `triage --ready` ->
  exit 0, no `not published` line; `seat` -> `writer: synced, ...`; `access` -> one `write:
  allowed` line.
- `POST /api/v1/call/server.stop` (header `X-Chantier-Board-Key: <key>`) -> 200; no `server` entry
  left in `server.json`; the address no longer answers; the background task ended with exit 0 and
  PID 20224 is gone (`tasklist`).
- After the stop, `file --unpublished` says `not published` again.

This is the specification's manual check for acceptance examples 1, 2 and 4, done as CLI steps. It
is not a live Griller agent session (the PR's Known gaps says the same).

## 4. The topic and the card read as areas 1 and 4

carried from 76f91c2: the card, the topic, `topics.json` and the CR's docs are byte for byte the same
patch, and the base touched none of them (`git diff --name-only 232d91e5 391df3e7` lists none).

- `help griller-offline` (judged at `76f91c223acd0362007c3b32aea01d4af5856338`): who is isolated
  (seat free or not alive; cannot tell: ask the user once and follow the answer), a live Chief of
  Staff with no writer records nothing, the flag and its commands, one line per episode,
  `01-intent.md`/`02-answers.md` as usual, no `sync now`, no spec-writer, spec-critic, `triage
  --ready` or `specified` line, a later server publishes, conflicts by `help writer`.
- `griller-skill.md`: the "Never" rules and the "Isolated:" line say the same and name `help
  griller-offline`.
- Run again at `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`: `CH help --for griller` -> lists
  `griller-offline: the surface's writer not running or stopped, in a Griller`.

## 5. Tests and the stopped writer

SHA `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`.

- `uv run --no-sync --project . python -m pytest` on `test_writer_commands.py`,
  `test_writer_cycle.py`, `test_access.py`, `test_writer_lines.py`, `test_help_topics.py`,
  `test_brief_bytes.py`, `test_lease_commands.py` `-q -n 4` -> `166 passed in 42.01s`.
- The `stopped` state (the writer's thread died) is proved by these tests only (the `[stopped]`
  cases); it was not reproduced in the real flow.

## 6. Long gate and CI

SHA `9f4b26115f314f12b63e25e30d7ac29fdcc90bd0`.

- `gh pr checks 627` (run 48583016716, `head_sha` the head, conclusion `success`): `just check`
  ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2: pass; `just eval-dry-run` ubuntu and windows:
  pass; `just scenario (ubuntu-latest)`: pass (9m10s,
  https://github.com/gsemet/chantier/actions/runs/48583016716/job/149281672123). That job is the
  project's long gate; its log has `ok surface-board (github): 403/403 checks`.
- The local gate log `work/gates/20261210-165854.log` has no pass at this head (it was waiting
  behind other CRs' gates and the Driver stopped it). The project owes the stack's Windows run on
  the top CR only (CR-611), so none is run or claimed here.

## 7. PR description

- Table, blast radius, Changes, Human decisions and Known gaps agree with the diff (unchanged
  patch) and claims 1-4.
- "Local gates at `76f91c2`: 1004 passed, 38 skipped" and "Review: approved at `76f91c2`": recorded
  in the Driver's notes of 14:58:16Z and 15:01:23Z; both carry to `9f4b261` (clean rebase, patch
  unchanged), and the lines do not say so yet (Wording below). `ship` flags these SHAs as outside
  the head's history.
- No visible change (plain command lines and card text): no screenshot line is owed. No `issue:`
  line, so no ticket is missing.

Wording: Deliverables: "two rules in the Griller's card" -> "three lines in the Griller's card"
Wording: Autonomous decisions: "it said a Griller always records nothing with no writer" -> "it said every command that writes the plan is refused with no surface server, with no exception"
Wording: Test plan: "- [ ] New or changed tests (writer commands, writer cycle, access, writer lines, help topics, brief sizes) and a scenario step: file with no server, then start one" -> "- [x] New or changed tests (writer commands, writer cycle, access, writer lines, help topics, brief sizes) and a scenario step: file with no server, then start one (CI at `9f4b261`)"
Wording: Test plan: "- [x] Local gates at `76f91c2`: `just check-changed origin/main`: 1004 passed, 38 skipped" -> "- [x] Local gates: `just check-changed origin/main`: 1004 passed, 38 skipped (carried from `76f91c2`: clean rebase, patch unchanged)"
Wording: Test plan: "- [ ] Evidence: before at `232d91e`, after at `76f91c2`" -> "- [x] Evidence (command transcripts): before at `391df3e`, after at `9f4b261`"
Wording: Test plan: "- [x] Review: approved at `76f91c2`" -> "- [x] Review: approved (carried from `76f91c2`: clean rebase, patch unchanged)"
Wording: Test plan: "- [ ] Verified" -> "- [x] Verified at `9f4b261`"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at `9f4b261`"

VERIFIED
