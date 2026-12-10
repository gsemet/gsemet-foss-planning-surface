# CR-610 verification

Head: 76f91c223acd0362007c3b32aea01d4af5856338

PR https://github.com/gsemet/chantier/pull/627 (head the same, `gh pr view 627 --json headRefOid`), base
`232d91e5`. Real flow on this Windows machine, on a scratch planning surface with its own `git init`,
bare remote and `CHANTIER_CONFIG_HOME`; no server had ever run on it. Full transcripts:
`verifier/evidence/local-no-server.log` and `server-later.log`; pairs: `before-after.md`.
The scratch project was removed at the end.

All claims below are judged at `76f91c223acd0362007c3b32aea01d4af5856338`. `CH` is
`chantier --project <scratch>/s/projects/demo` run from the PR's worktree.

## 1. No server: the flagged writes work and say `not published` (spec areas 2; examples 1, 2, 4)

- `CH file "Idea one"` -> exit 2, `error: file: the surface's writer is not running: nothing written; ...
  ; an isolated Griller: add `--unpublished` (`help griller-offline`)`; no file created. Same text
  as the base's, plus that hint (spec area 3).
- `CH file "Idea one" --unpublished` -> exit 0, `filed .../1-inbox/idea-one`, `writer: not running:
  written on this machine, not published; a surface server started later publishes it`.
- `02-answers.md` written by hand into the folder.
- `CH summary set <inbox> ...` without the flag -> exit 2, nothing written; with `--unpublished` ->
  exit 0 and the `not published` line.
- `CH triage <inbox> --priority P1 --unpublished` -> exit 0, `triaged .../2-backlog/P1/idea-one
  (P1)`, the line; the answer moved with the folder. `--priority P2`, `summary set` in P2 and
  `triage --inbox --unpublished` the same.
- `CH seat` -> `writer: not running: writes to the surface are refused (but the inbox's and the
  backlog's, written with `--unpublished`, kept on this machine unpublished; for an isolated
  Griller: `help griller-offline`); ...`.
- `CH access` -> `write: refused: ...` then `write: inbox and backlog: allowed with --unpublished,
  kept on this machine, not published`.
- Before (base): `file --unpublished` -> `unrecognized arguments`; `seat` and `access` name no
  exception.
- No commit in the surface, nothing pushed; the items stay untracked and readable
  (`git status --porcelain`).

## 2. No server: every other write stays refused, nothing written

- `CH triage <P1> --ready --unpublished`, `CH triage <P1> --done --note answered --unpublished`,
  `CH models set coder anthropic/claude-sonnet-5-5 --host claude` -> exit 2 each; output equal
  character for character to the base's without the flag; files under `projects/` unchanged (hashes).
- `--running-batch --unpublished` (no open batch), `--abandon --unpublished`, `models set
  --unpublished`, `summary label --unpublished` -> exit 2, nothing written.
- On a `3-ready` CR, after the server stopped: `triage --inbox --unpublished`, `triage --priority P1
  --unpublished`, `summary set --unpublished` -> exit 2, `nothing written`, files unchanged.
- Note, not the CR's: base and head alike create `changes/.gitignore` (and `.lifecycle.lock`) on a
  first refused command. "Nothing written" is measured after that.

## 3. A server started later publishes the same files, once

- `CH serve --ui none --host 127.0.0.1 --port 0 --stop-idle` (host background task) -> PID 33708,
  published after 32 s, default writer timings.
- `git --git-dir <scratch>/r.git log --name-status 880b3aa..main` -> one commit `9fd4422 chantier:
  demo: 6 files`, adding among them `2-backlog/P1/idea-one/{intake/request.md,02-answers.md,
  summary.json}`, each once; one `idea-one` folder; `git show main:.../02-answers.md` holds "Answer
  recorded with no server."
- Live writer: `file --unpublished` and `summary set --unpublished` exit 0 with no `not published`
  line; `seat` -> `writer: synced, ...`; `access` -> one `write: allowed` line.
- `POST /api/v1/call/server.stop` (header `X-Chantier-Board-Key: <key>`) -> 200, process exit 0, no
  `server` entry in `server.json`, PID 33708 gone, port 54024 silent.
- After the stop, `file --unpublished` says `not published` again.

This is the specification's manual check for acceptance examples 1, 2 and 4, done as CLI steps. It
is not a live Griller agent session (the PR's Known gaps says the same).

## 4. The topic and the card read as areas 1 and 4

- `CH help griller-offline`: who is isolated (seat free or not alive; cannot tell: ask the user once
  and follow the answer), live Chief of Staff with no writer records nothing, the flag and its
  commands, one line per episode, `01-intent.md`/`02-answers.md` as usual, no `sync now`, no
  spec-writer, spec-critic, `triage --ready` or `specified` line, a later server publishes, conflicts
  by `help writer`.
- `griller-skill.md`: "Never" split in two lines (no git in a surface; with no writer: live seat ->
  record nothing, cannot tell -> ask once, else isolated), one "Isolated:" line in "How you grill",
  `help griller-offline` named.
- `help --for griller` lists `griller-offline` with the trigger "the surface's writer not running
  or stopped, in a Griller".

## 5. Tests and the stopped writer

- `uv run --no-sync --project . python -m pytest` on `test_writer_commands.py`,
  `test_writer_cycle.py`, `test_access.py`, `test_writer_lines.py`, `test_help_topics.py` -> `135
  passed`, among them `..._unpublished_writes_the_inbox_and_the_backlog[stopped]` and
  `..._names_the_unpublished_exception[stopped]`.
- The `stopped` state (the writer's thread died) is proved by these tests only; it was not
  reproduced in the real flow.

## 6. Long gate and CI

- `gh pr checks 627` at the head: `just check` ubuntu, windows 1/2 and 2/2, macos 1/2 and 2/2: pass;
  `just eval-dry-run` ubuntu and windows: pass; `just scenario (ubuntu-latest)`: pass (8m4s,
  https://github.com/gsemet/chantier/actions/runs/48575039549/job/149253126680). That job is the
  project's long gate.
- No local `chantier gate` was run: the pass at the head exists, and `status` prints `long gate
  owed: none` for batch-35. The stack top's Windows run is not claimed here.

## 7. PR description

- Table, blast radius, Changes, Human decisions and Known gaps agree with the diff and claims 1-4.
  "The board's Griller is allowed `summary set` with any trailing text": `griller_host.py`,
  `summary set {cr} --title *`.
- "Local gates at `76f91c2`: 1004 passed, 38 skipped": `work/conflict-resolver/conflicts.md` and the
  Driver's note of 14:58:16Z (not rerun).
- "Review: approved at `76f91c2`": log, 15:01:23Z, `move 08e76b9..76f91c2 (conflict) inspector
  approved`.
- No visible change (plain command lines and card text; no page, diagram or coloured output): no
  screenshot line is owed. No `issue:` line, so no ticket is missing.

Wording: Deliverables: "two rules in the Griller's card" -> "three lines in the Griller's card"
Wording: Autonomous decisions: "it said a Griller always records nothing with no writer" -> "it said every command that writes the plan is refused with no surface server, with no exception"
Wording: Test plan: "- [ ] New or changed tests" -> "- [x] New or changed tests (CI at `76f91c2`)"
Wording: Test plan: "- [ ] Evidence" -> "- [x] Evidence (command transcripts)"
Wording: Test plan: "- [ ] Verified" -> "- [x] Verified at `76f91c2`"
Wording: Test plan: "- [ ] CI green" -> "- [x] CI green at `76f91c2`"

VERIFIED
