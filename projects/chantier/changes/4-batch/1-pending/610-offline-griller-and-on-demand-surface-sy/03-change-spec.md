# A Griller with no writer files and grills locally, unpublished

## Goal

A user opens a plain session on a machine where no surface server runs (no Chief of Staff started
yet, or one on another machine it cannot reach, behind a corporate firewall for instance) and
starts a Griller. Today the Griller reads `writer: not running` in `$CHANTIER seat`, records
nothing and waits for a Chief of Staff (`griller-skill.md`, "Never"), and `file`, `triage` and
`summary set` are refused by the store (`store/surface.py`, `SurfaceStore.check_publish`,
"`<command>`: the surface's writer is not running: nothing written; ..."). The owner wants the
Griller to work there:

- it files and grills anyway, in the normal Markdown layout of the CR folders, says once that
  nothing is published, and a surface server started later publishes the same files with no
  import, no duplicate and no separate format (offline-Q5, offline-Q1: no "offline mode");
- it files and grills; the specification waits for a Chief of Staff (offline-Q4, repeated in the
  first offline-Q6);
- beside a live Chief of Staff on this machine whose watcher the user declined, it records nothing,
  as today (offline-Q9).

This CR is the first of two (offline-Q10, « Deux »): local grilling only. The server an isolated
Griller starts, its watcher and the take-over by a Chief of Staff are the CR
`griller-starts-the-server` (`2-backlog/P1/griller-starts-the-server`); this CR neither starts nor
stops a server or a watcher.

## Decisions of the grill (02-answers.md)

| Answer | Decision | In this CR |
|---|---|---|
| offline-Q1 | No separate offline mode; a Griller that sees no Chief of Staff offers the server; a Chief of Staff takes it over later. | No offline mode, no offline format (areas 1, 2). The offer and the take-over: `griller-starts-the-server`. |
| offline-Q2 | "Démarrer le serveur": publication is the server's writer. No one-shot publication command. | `sync now` unchanged; no publication command added (area 2). The start: `griller-starts-the-server`. |
| offline-Q3 | Publish after each answer. Superseded by the second offline-Q6. | Nothing: see offline-Q6. |
| offline-Q4 | An isolated Griller files and grills; the specification waits for a Chief of Staff. | Area 1. |
| offline-Q5 | On a no, or a server that does not start: file and grill locally, say nothing is published; a server started later publishes. | Areas 1, 2. With no server offered (this CR), the local path is the one taken. |
| offline-Q6 (first) | Repeats offline-Q4. | Area 1. |
| offline-Q6 (answer) | The server's writer publishes by itself, as today; the Griller runs no `sync now` after an answer. | Areas 1, 2: no publication step; the writer's next cycle commits the local files. |
| offline-Q7 | What the Griller's watcher tells. | `griller-starts-the-server` (this CR runs no watcher). |
| offline-Q8 | A host with the board but not the watcher: continue locally. | Holds as is: this CR's Griller always continues locally (area 1); the rest is `griller-starts-the-server`. |
| offline-Q9 | A live Chief of Staff on this machine whose watcher the user declined: the Griller records nothing. | Area 1. |
| offline-Q10 | Two CRs; this one keeps local grilling only (the drafted spec's section 1's local path, 5 and 6). | Whole spec. |
| Critic, finding 4 (the user's « Les importantes seules ») | With no writer or a stopped one, only a caller asking for it explicitly, by a flag the Griller's card names, writes the inbox and the backlog unpublished; the board and every other command keep today's refusal. | Area 2. |
| Critic, findings 1, 6, 9, 7 | Applied as their stated fixes (below). | Areas 2, 3, Evidence. |
| After the second critic run (the user's « Les importantes seules ») | A Griller that cannot tell whether the seat's session is alive on this machine asks the user once and follows the answer. | Words, areas 1, 4, Evidence 7. |

The merged request (`intake/merged-allow-isolated-grillers-to-start-the-sur.md`) adds one
constraint, kept: the publishing and collaboration safeguards stay (one writer per surface and
machine, no force push, conflicts surfaced), and nothing assumes two machines can talk to each
other.

## Words

- **The seat is this machine's.** `seat.json` is in `IGNORED` (`core/files.py`): it is never
  published, so `$CHANTIER seat` names only a session of this machine. A Chief of Staff on another
  machine never shows in it.
- **Isolated Griller**: a Griller session whose `$CHANTIER seat` shows the writer `not running` or
  `stopped`, and whose seat is free or names a session the host's reference
  (`$CHANTIER host list-sessions`, `help seat`) does not show alive.
- **A seat it cannot tell.** The `list-sessions` row cannot always say whether the seat's session
  is alive here (Copilot: "the seat's session always looks stopped"; Claude Code: untested, no
  tool recorded). Then the Griller asks the user once, in the shape of the Chief of Staff's "looks
  stopped" line (`session-start.md`), whether that session still runs on this machine, and
  follows the answer: yes, it is live (record nothing, offline-Q9); no, it is isolated (the local
  path, offline-Q5). It asks again only when the seat names another session.
- **Unpublished write**: a write of the planning folder made with no live writer, kept on this
  machine; the surface's writer commits and pushes it at its first cycle once a server runs.

## What changes

### 1. The Griller's card (`skills/chantier/references/griller-skill.md`)

- The "Never" line "In a planning surface: commit, pull and push nothing; with `writer: not
  running` or `stopped` in `$CHANTIER seat`, record nothing, say so in one line and wait for a
  Chief of Staff to start the server (`help writer`)" becomes two rules:
  - In a planning surface: commit, pull and push nothing (unchanged).
  - With the writer `not running` or `stopped`: an isolated Griller files and grills as usual,
    passing the flag of area 2 to `file`, `triage` and `summary set`, and says once per episode, in
    one line in the user's language, that its writes are kept on this machine and not published,
    and that a surface server started later publishes them (`help griller-offline`). With the seat
    naming a live session (the Chief of Staff whose watcher the user declined, offline-Q9): record
    nothing, say so in one line and wait for that Chief of Staff to start the server, as today.
    With a seat whose session it cannot tell alive: ask the user once, as "Words" says, and follow
    the answer.
- **How far an isolated Griller goes** (offline-Q4), one line in "How you grill": an isolated
  Griller files, triages to the inbox or a priority row and grills; at "grilled enough" it records
  the destination as usual, then tells the user the specification waits for a Chief of Staff, and
  starts no spec-writer or spec-critic and runs no `triage --ready`. The flag never goes on a write
  outside the inbox and the backlog (area 2 refuses it anyway).
- **No publication step** (offline-Q6): the Griller runs no `$CHANTIER sync now` after an answer
  or after `file`; with no writer, nothing is published until a server runs.
- The ending's `[griller→chief-of-staff] <slug> specified` line and `triage --ready` stay for a CR
  that was specified; an isolated Griller sends neither, since it specifies nothing.
- "Start the board or the watcher; only the Chief of Staff does" is unchanged
  (`griller-starts-the-server` changes it).
- The card keeps one line per rule and names `help griller-offline` for the rest.

### 2. The store: the explicit unpublished write (`store/surface.py`, `store/base.py`, `writer/lines.py`, `commands/intake.py`, `commands/summary.py`, the commands' declarations)

Today `SurfaceStore.check_publish` refuses any published write while `lines.refused(git_dir)` holds
(no `writer` entry, or one in `stopped`). Finding 4's answer: only a caller that asks for it
explicitly passes.

- **The flag.** `file`, `triage <item> --inbox` / `--priority P<n>` and `summary set` take a flag
  (provisional name `--unpublished`; the CLI knows no role, so the flag says what the write is, not
  who asks). With the flag, no live writer (no entry, or `stopped`), and every path the command
  hands to `check_publish` lying in `1-inbox/` or `2-backlog/P1`...`P4` (the item's folder, before
  and after a move, its `intake/request.md`, its `summary.json`), the write is made and the command
  prints one line in place of the refusal (provisional text: `writer: not running: written on this
  machine, not published; a surface server started later publishes it`; for `stopped`, the same
  with the writer's reason). Paths `IGNORED` already passes (the dashboard's `STATUS.md`, the
  journal's `arrived@1` line in `forge-journal.jsonl`) are unchanged.
- **With a live writer** the flag changes nothing: the write is published as today, with today's
  lines.
- **Refused as today, flag or not**: a path outside the inbox and the backlog (`3-ready`,
  `4-batch/`, the archives, the trash, the project's `chantier.yaml` and every `config=True`
  check), so `triage --ready --unpublished`, `triage --done --unpublished`, a move into `3-ready`
  or a batch, `models set` and every command that does not declare the flag keep today's refusal
  text and exit 2, nothing written. A batch and the configuration are never written unpublished.
  (`seat take` is not refused today, `seat.json` being local: it is not part of this rule; critic
  finding 1.)
- **The board and the board's Griller are unchanged**: the server's writes (`board/`, the backlog
  edits and moves, `config.put`) and `board/griller.py`'s refusal never pass the flag, so the web
  client's texts (`writer.box.off`, `writer.box.stopped`: "rien n'est écrit d'ici là") stay true.
  A `cli.run` through a profile needs a running server, so a writer runs there.
- **The Chief of Staff** does not use the flag: its card's rule ("With `writer: not running` or
  `stopped` record nothing", `chief-of-staff.md`) is unchanged; only the Griller's card names the
  flag.
- **Later publication** needs no change to the writer: its cycle reads `git status --porcelain=v1
  -z --untracked-files=all` on the published paths (`writer/git_ops.py`, `writer/paths.py`) and
  commits what it finds, whoever wrote it and when. Conflicts with another machine's pushes follow
  `help writer` (rebase, never a force push).
- **`sync now`** keeps its present behaviour and texts (offline-Q2): with no writer it still says
  none runs; no one-shot publication command is added.

### 3. Texts that say every write is refused with no writer (critic finding 6)

Each names the exception in its own words ("but the inbox's and the backlog's, written with
`--unpublished`, kept on this machine unpublished"), where its reader may meet it:

- `writer/lines.py`, `state_line`'s `not running` and `stopped` texts ("writes to the surface are
  refused; for the Chief of Staff: ..."): add the exception and "for an isolated Griller: `help
  griller-offline`". `refusal` (the refusal printed by a command) is unchanged but for the commands
  that declare the flag, which add "; an isolated Griller: add `--unpublished` (`help
  griller-offline`)".
- `commands/access.py`: with no writer or a stopped one, its `write: refused: ...` line gains a
  second line, `write: inbox and backlog: allowed with --unpublished, kept on this machine, not
  published` (provisional). The Griller's card sends a Griller to `access` on a refusal.
- `references/topics/writer.md`: "with no writer a write to the surface is refused" names the
  exception; the last sentence "A Griller with the writer not running or stopped records nothing."
  becomes "A Griller with the writer not running or stopped: `help griller-offline`."
- `references/topics/board.md`: "With no server, a write to the planning surface is refused" names
  the exception (`help griller-offline`).
- `references/topics/watcher.md`: "A no starts neither: writes to the surface are refused, ..." is
  the Chief of Staff's: unchanged (the Chief of Staff uses no flag).
- `references/chief-of-staff.md` (its "record nothing" line): unchanged, as area 2 says; the
  finding's narrowed wording is not applied there, because the Chief of Staff never writes
  unpublished.
- Docs: `docs/planning-folder.md` ("with no writer running, a write to the surface is refused"),
  `docs/planning-modes.md` ("with no writer, nothing is written") and `docs/protective-rules.md`
  (row P18: the Griller's card quote and the refusal text) name the exception and the new rule.

### 4. New topic `skills/chantier/references/topics/griller-offline.md`

Registered in `references/topics.json` for the role `griller` (with its `trigger`: "the surface's
writer not running or stopped, in a Griller"). It says, short: who is an isolated Griller (the
seat is this machine's; free or not alive; a seat it cannot tell: ask the user once and follow
the answer); the flag and the commands that take it; the one line
per episode; that the Griller writes `01-intent.md` and `02-answers.md` as usual; no `sync now`
(offline-Q6); no spec-writer, spec-critic or `triage --ready` (offline-Q4); a live Chief of Staff
with no writer: record nothing (offline-Q9); a server started later, by any session, publishes
the files at its writer's first cycle, conflicts by `help writer`.

## Out of scope

- The server an isolated Griller starts, its watcher, what that watcher tells, the take-over by a
  Chief of Staff, the host rows and the `AGENTS.md` rule they need (offline-Q1's server, Q2's
  start, Q7, Q8's board): CR `griller-starts-the-server`.
- An offline board, an offline batch, an offline specification (offline-Q4), or any role but the
  Griller writing with no writer.
- A one-shot publication command, a change to `sync now`, a `sync now` run by the Griller
  (offline-Q2, offline-Q6).
- The board's writes and the board's Griller with no writer: refused as today (finding 4).
- The Chief of Staff's rule with no writer.
- Two machines talking to each other.

## Evidence

Tests (`skills/chantier/scripts/cli/tests/`, few, parametrized, in-process):

1. `test_writer_commands.py`, parametrized over no `writer` entry and a `stopped` one: `file
   --unpublished` into the inbox, `summary set --unpublished` on an inbox folder and a
   `2-backlog/P2` folder, `triage --priority P1 --unpublished` and `triage --inbox --unpublished`
   succeed, write the usual files, and print the `not published` line.
2. Same file, parametrized: with no writer, `file` and `summary set` without the flag,
   `triage --ready --unpublished`, `triage --done --unpublished` and `models set` keep today's
   refusal text, exit 2, nothing written (no `seat take` row: finding 1).
3. Same file: with a live writer, `file --unpublished` writes and prints today's lines, no
   `not published` line.
4. `test_writer_cycle.py`: files written with the flag and no writer, then a writer cycle on the
   rig: the bare remote holds the filed CR and its `summary.json`, once.
5. `test_access.py`: with no writer, `access` prints the refused line and the
   `inbox and backlog: allowed with --unpublished` line; with a live writer, today's line only.
6. `test_writer_lines.py`: the `not running` and `stopped` `writer:` lines name the exception and
   `help griller-offline`.
7. A structure test reading the shipped files at the head under test (`griller-skill.md`,
   `topics/griller-offline.md`, `topics/writer.md`, `topics/board.md`, `topics.json`): the
   Griller card's "record nothing ... wait for a Chief of Staff" sentence is kept only for a live
   seat (offline-Q9); the card or the topic says that a seat whose session cannot be told alive
   is asked of the user once; the card names the flag and `help griller-offline`; neither the card nor the
   topic tells the Griller to run `sync now` (offline-Q6); `griller-offline` is registered for
   `griller`. The card and topic size figures the tests hold are updated.

`just scenario` (the long gate; the CR changes the CLI and the cards): its surface part runs one
Griller step with no server (`file --unpublished` of an inbox CR, one answer written in
`02-answers.md`, `summary set --unpublished`), then starts the server, and checks that the remote
holds the filed CR and its recorded answer after the writer's first cycle (critic finding 9).

Hosts: this CR depends on no host row (no watcher, no board, no background command), so no host
mark is claimed (critic finding 7 has no row left in this part).

A manual check, the request's acceptance examples 1, 2 and 4, once on the user's Windows machine
before the PR is called ready: (1) board and watcher stopped, a Griller files an inbox request and
records answers in the normal layout; (2) it does not stop on `writer: not running`; (4) the files
stay readable locally, the Griller says they are not published, and a server started later
publishes them. Examples 3 and 5 belong to `griller-starts-the-server`.

## Questions for the Chief of Staff

None. The last open point (a seat whose session cannot be told alive) was settled after the
second critic run: ask the user once and follow the answer ("Words", areas 1 and 4).
