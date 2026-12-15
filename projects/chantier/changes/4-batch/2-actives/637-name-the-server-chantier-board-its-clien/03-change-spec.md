# Name the server Chantier Board, its clients Chantier Web and Live

## Goal

Today one process has four names ("the surface server", "the board", "the forge hub", "the writer"),
and "board" also means the web page and Claude Code's pane. The user wants one vocabulary,
everywhere it is living text, the code included:

- **Chantier Board**: the server, the one process per planning surface and machine that holds
  everyone's state (record, planning folder, journal, the forge reads, the publishing of the plan).
  It is what is started, restarted and replaced. Command: `chantier board`.
- **The forge reader** (was "the forge hub"): the Board's function that reads the forge,
  read-only, and appends journal lines.
- **The planning sync** (was "the writer", "the surface's writer"): the Board's function that
  commits, rebases and pushes the planning surface's published paths. Its printed line is
  `planning sync: ...`.
- **Chantier Web**: the page in the browser, a client of the Board. Command: `chantier web`.
- **Chantier Live**: the terminal client, a client of the Board. Command: `chantier live`
  (unchanged).
- **Chantier Pane** (was "the CR board"): the read-only pane over the planning folder in Claude
  Code. Command: `/chantier-pane` (was `/chantier-board`). It works only in Claude Code for now.

"Surface" alone means only the planning surface (the repository). The commands are renamed with
no backward compatibility: no alias, no old name accepted. What is already on disk (the Board's
files in the git folder, the identity file's keys, `STATUS.json`'s `services` keys, the journal
lines' `source` values) keeps being read under its old name and is migrated. An older build still
alive during the update never serves the same surface beside the new one.

This CR lands before the items `docs-sphinx-rtd`, `surface-getting-started`, `docs-style-guide`,
`shortcut-commands`, `card-inventory-open-rows` and `server-foreman`, which are re-read against the
new names when they are specified.

## Decisions (from `02-answers.md`)

| # | Decision |
|---|---|
| A1, A2 | The server is "the Chantier Board"; no other name (Grue, Blackboard, Whiteboard, Share board, Baraque set aside). |
| A3 | The clients are "Chantier Web" (browser page) and "Chantier Live" (terminal). |
| A4, A8, A10 | `serve` becomes `chantier board`, `webui` becomes `chantier web`, `live` stays. No alias, no old name kept; every card and text migrated. (A4's "unchanged for now" is superseded by A8 and A10.) |
| A19 | The `board` group (`board serve|webui|live|login|logout|watch`) goes: `chantier board` is the server; `live`, `login`, `logout` and `watch` stay top-level only. |
| A5 | `docs/surface-server.svg`, `docs/how-chantier-works.svg` and `docs/batch-flow-server.svg` are in scope. "Surface" alone stays only where it means the planning surface (as in `planning-modes.svg`). |
| A6 | "Surface server" disappears everywhere: write "Chantier Board". |
| A7, A23, A24 | The forge hub becomes "the forge reader", the writer "the planning sync", in the pages for people, the agents' texts (cards, help topics, `AGENTS.md`) and the code. A23 replaces A7. |
| A26 | The rename goes all the way in the code: the packages `hub/` and `writer/`, the API names (`writer.sync`, the `writer` field), the identity file's keys (`server`, `hub`, `writer`) and the journal lines' `source` values (`hub`, `writer`); the old values are still read wherever they are already on disk. |
| A27 | The printed line is `planning sync: ...` (not `sync:`, not `writer:`), so it is not mistaken for uv's `sync pending:`. This replaces the Round 9 `sync:` consequence. |
| A28 | The help topics `writer` and `writer-off` become `planning-sync` and `planning-sync-off`; `help sync` stays the checkout's sync. |
| A9, A16, A34 | `docs/surface-server.svg` is renamed `docs/chantier-board.svg`, rebuilt (not patched) and simplified, with fewer sentences; the other diagrams take the new names. The redesign and the sync with the code are made before the batch, outside this CR, by an Opus sub-agent the Chief of Staff starts (the user's yes names Opus for it); this CR only places and checks the result (section 11). |
| A20, A29 | In this CR: `docs/web-board.md` becomes `docs/chantier-web.md`, its screenshots folder `docs/web-board/` becomes `docs/chantier-web/` and the screenshots are redone with the "Chantier Web" header; `docs/boards.md` becomes `docs/views.md`; every link fixed. (A29's "CR pane" is replaced by A36.) |
| A32, A36 | Claude Code's pane is "Chantier Pane", everywhere, with its command: `/chantier-board` becomes `/chantier-pane` (no old name), the title "CR board" becomes "Chantier Pane", the pane id follows; its screenshots (`docs/board-mod-*.png`) are redone; the docs say it works only in Claude Code for now. A36 replaces A32's "CR pane" wording. |
| A11, A35, A39 | P10 names a user's own allow rule that names `chantier serve`, `chantier webui`, `chantier board serve` or `chantier board webui`, with its replacement, in each of the three settings files it reads (`~/.claude/settings.json`, `.claude/settings.json`, `.claude/settings.local.json`); the Chief of Staff replaces those rules in all three on the user's one yes and touches nothing else; `AGENTS.md`, `allow-rules.md` and the Chief of Staff's card permit that replacement for the three files. A39 widens A35. |
| A12, A17, A22, A24, A25 | One file per lock, each `board-<function>.lock`: `hub.lock` becomes `board-forge.lock`, `writer.lock` becomes `board-sync.lock`; `server.json` becomes `board.json`, `server.json.lock` becomes `board.json.lock`, `writer.wake` becomes `board-sync.wake`. The code reads the old names and migrates to the new ones. |
| A31, A37 | No double is the requirement: an older build never serves the same surface beside the new Board, so never two Boards or two planning syncs. An older watcher still alive ends with one of its existing end lines (it names the board, not the session), quoted in the PR; the new `help board-restart` says what to do with that line. A37 drops the claim of a "restart the session" line. |
| A33, A38 | `STATUS.json`'s `services.server`, `.hub`, `.writer` (read by Chantier Pane): the new keys are the final state, written and described; the pane reads the new keys, else the old ones; the CLI's next write holds the new keys only; nothing is rewritten on read. A38 corrects A33's "read once and replaced". |
| Chief of Staff's consequences (Round 9, from A6 and A23) | `started_by: [surface-server]` in `roles.yaml` and `roles_data.py` becomes `board`; the journal's `sync-*@1` lines keep their names. (Its `sync:` line is replaced by A27.) |
| A30 | The API op `server.stop` becomes `board.stop`; the new client falls back to `server.stop` when an old board refuses `board.stop` as unknown, so the first `chantier board --restart` after the update can stop a board still on the old build. |
| A13 | History is not touched: published release notes, CR archives, eval reports and results keep the old names. Only living texts change. |
| A14 | The board's Griller keeps its name and its `board-griller` agent; the text says "the Griller of the Chantier Board". |
| A15 | One CR, P1. |
| A18 | The degraded mode in which a Griller uses only the Board's publishing keeps working through the rename and stays named (section 6). |

## What changes, area by area

### 1. The commands (CLI)

- `skills/chantier/scripts/cli/src/chantier/declare/serve.py`: the command registered as `serve`
  is registered as `board`, with the same handler and every option (`--host`, `--port`, `--seat`,
  `--clock`, `--ui`, `--new-key`, `--stop-idle`, `--seatless`, `--forge-always`, `--restart`). Its
  help says "the Chantier Board", "Chantier Web" for the page, "the planning sync's last cycle" for
  "its writer's last cycle", "read the forge" for the forge reader. The module may be renamed.
- `declare/webui.py` and `commands/webui.py`: `webui` becomes `web`; its help says "print Chantier
  Web's link, with its key; start the Chantier Board, detached, when none runs (...)". Its lines
  (`STOPS_IDLE` "(webui started it)", `NOT_STARTED` "webui: ... run {cli} serve ...") say `web` and
  `board`.
- The `board` group goes (A19): `declare/board.py` stops being a group of six actions. Its other job
  stays: writing each remaining fold's "also accepted:" lines (`near_misses.FOLDS`, `HOSTS`), moved
  wherever the Coder sees fit (it is registered last today for that reason). The six `FOLDS`
  entries `("serve", "board serve")`, `("webui", "board webui")`, `("live", "board live")`,
  `("login", "board login")`, `("logout", "board logout")` and `("watch", "board watch")` go, with
  the comment that names "the `board` six". `serve`, `webui`, `board serve`, `board webui`,
  `board live`, `board login`, `board logout` and `board watch` are no longer accepted anywhere;
  `cli.py`'s `--help` grouping (`sub.choices["board"]._actions`, the `board` branch of the folds'
  help) follows.
- `skills/chantier/roles.yaml`: the Foreman's `commands:` list names `watch` in place of `board
  watch`; any other `board <action>` in role data follows.
- Every place that spawns or names the server command uses `board`:
  - `hub/feed.py` `serve_argv` (the watcher's start: `board --seat <id> --stop-idle`, or
    `board --stop-idle --seatless`) and its docstring;
  - `commands/webui.py` `board.spawn([... , "serve", "--stop-idle"], ...)`;
  - `cli.py` (`if args.cmd != "serve"`, the imports of `serve`, `webui`);
  - `core/remote_wire.py` `NEVER_REMOTE` (`"serve"`, `"webui"` become `"board"`, `"web"`);
  - `launcher.py` `_holder`: a held process whose subcommand is `board` with `--stop-idle` and no
    `--seat` reads `(started by web)`, a seatless one (`--seatless`) reads as the seatless Board
    (section 6).
- `board/running.py` `find_pid` keeps matching a process of an older build (`serve`, and the even
  older `board`), since that is detecting a running process, not accepting a command; its docstring
  and `silent_text` ("then run serve again") say `chantier board`.
- Every printed line, refusal and help text naming `serve`, `webui`, "the surface server", "the forge
  hub", "the hub" (the function), "the writer" or "the surface's writer" says `board`, `web`, "the
  Chantier Board", "the forge reader" and "the planning sync". Files known to hold them:
  `board/restart.py`, `board/start_lines.py`, `board/claim.py`, `board/options.py`, `board/static.py`,
  `board/api/ops.py`, `board/key_page.py`, `board/writer_api.py`, `clients/remote.py`,
  `commands/live.py`, `commands/login.py`, `commands/preflight.py` (P13 "the surface's writer runs"
  becomes "the planning sync runs"), `commands/seat.py`, `commands/msg.py`, `declare/remote.py`,
  `declare/watch.py`, `declare/live.py`, `playbook/board_check.py`, `playbook/layers.py`,
  `hub/lock.py`, `hub/state.py`, `hub/watch_lines.py`, `hub/loop.py`, `hub/board_text.py`,
  `hub/sync_text.py`, `writer/lines.py`, `writer/surface.py`, `core/newer_data.py`,
  `status/figures.py`, `__init__.py`. Among them the newer-data refusals quoted in `AGENTS.md`:
  `refused: data written by a newer chantier; this board (<running>) is read-only until it is restarted on the newer build (chantier board --restart)`
  and the `cli.run` one (`chantier board --restart there`).
- The `writer:` line (`writer/lines.py`: `writer: synced, pushed HH:MM`, `writer: pending, ...`,
  `writer: offline since ...`, `writer: conflict with the remote on ...`, `writer: blocked (...)`,
  the refused-write `REFUSED` text, the `--unpublished` `HINT`; printed by `status`, `seat`, P13 and
  `sync`) becomes the `planning sync:` line (A27), with the same states (`planning sync: synced,
  pushed HH:MM`, `planning sync: not running`, `planning sync: stopped`, ...). The launcher's
  `sync pending: held by ...` (uv's sync) does not change. Every card that quotes the `writer:` line
  follows.
- The excluded-command lists of `cli.run` and of a profile (`login`) name `board` and `web` in
  place of `serve` and `webui`, wherever they are printed or documented.

### 2. The code rename (A26)

The exact identifiers are the Coder's, spelled in the new vocabulary and in each place's existing
style; none keeps "hub" or "writer" for these functions, nor "surface server".
- **Packages**: `skills/chantier/scripts/cli/src/chantier/writer/` takes the planning sync's name;
  `hub/` takes one new name, with no restructuring (its modules stay together; the Coder picks the
  identifier). Modules named after the old words (`board/writer_api.py`, `commands/writer_line.py`,
  the hub's `board_text.py` where it means the hub) follow. Every import, packaging entry
  (`pyproject.toml`, `scripts/hatch_build.py` if it lists them), test, card path and doc path
  follows. The `AGENTS.md` sentences that name `board/`, `hub/`, `writer/`, `clients/web/` as the
  Board's code (the dev-mode restart trigger, also in `topics/board-restart.md`) name the new
  packages.
- **API** (`board/api/ops.py`, `board/api/protocol.json`, `board/api/topics.py`, `board/reads.py`,
  `board/writer_api.py`, `scripts/protocol_schema.py`, `docs/server-api.md`): the op `writer.sync`
  and the `writer` field of `board.get` and of the `board` topic take the planning sync's name; the
  web client and Chantier Live follow. No old op or field is accepted: the protocol is not on disk
  (A8, no backward compatibility). `AGENTS.md`'s list of the ops a read-only Board still answers
  names the new op.
- **`server.stop` becomes `board.stop`** (A30): the op in `board/api/ops.py` (its table and its
  allow-list of ops a read-only Board still answers), `board/api/protocol.json`,
  `scripts/protocol_schema.py`, `docs/server-api.md` and `AGENTS.md` ("`server.stop` (refused while a
  client's command runs)", the read-only list, the take-over's "second sender"). The new Board
  answers `board.stop` only. The senders, `chantier board --restart` (`board/restart.py`) and a
  Chief of Staff's take-over of a seatless Board, send `board.stop`; when the running Board answers
  that the op is unknown (an old build), they send `server.stop` once and go on as today. That
  fallback is the one old name the client keeps, and only as a sender: no Board accepts
  `server.stop`.
- **Identity file keys** (`hub/state.py` `SERVER, HUB, WRITER = "server", "hub", "writer"`, the
  readers of section 3): the entries of `board.json` take the new names (the Board, the forge
  reader, the planning sync); a reader still reads the old keys in an old `server.json` or in a
  `board.json` that holds them, and the next write writes the new keys only.
- **`STATUS.json`'s `services` keys** (A33, A38; `status/write.py` `services_view` and its
  `"writer": _picked(writer, ...)`): `services.server`, `services.hub` and `services.writer` take the
  new names, which are the final state, written by the CLI and described in the type and the pane's
  text. Chantier Pane reads the new keys, else the old ones; the CLI's next write of `STATUS.json`
  holds the new keys only; nothing is rewritten on read. The readers follow: `types/index.d.ts`
  (`ChantierServices`: `server`, `hub`, `writer`; the old keys stay declared as optional for the
  fallback) and `hooks/register.tsx` (`servicesWords`, the Services fold, the
  `views.some(v => v.index?.services?.server)` reads), with `hooks/register.test.tsx`; `just mod`
  passes before the PR (the agent runs it itself; one that cannot stops and says so).
- **Journal `source` values** (`hub/journal.py` `SOURCES = ("hub", "board", "cli", "poller",
  "writer")`, `writer/surface.py`'s `journal.append(..., "writer")`, the forge reader's appends): new
  lines write the forge reader's and the planning sync's values; every reader (the watchers,
  `status`, the Board's `events` topic, `scripts/journal_schemas.py`, `hub/schemas*.py`) still
  accepts `hub` and `writer` in lines already written. `forge-journal.jsonl` is never rewritten.
- **The web client's files and route** named after the writer (`clients/web/css/writer.css`,
  `js/ui/writer.js`, `js/ui/writer-events.js`, `js/ui/writer-tick.js`, the names in
  `css/tokens.css`, the page's route and label, `DESIGN.md`), and `scripts/docs_screenshots.py`'s
  names (the `writer-pc.png` and `writer-phone.png` screenshots included).
- Not renamed: the journal line types (`sync-*@1`, `arrived@1`, `board@1`, `config@1`), the `board`
  API topic and `board.get`, the clients' `User-Agent` words (`chantier-live`, `chantier-watch`,
  `chantier-remote`), the `chantier sync now` command, the board's Griller (`board-griller`,
  `chantier-board-griller`, `board/griller*.py`).

### 3. The Board's files in the git folder (data migration)

| Old (git folder, `chantier/`) | New | Defined in |
|---|---|---|
| `hub.lock` | `board-forge.lock` | `hub/lock.py` `LOCK` |
| `writer.lock` | `board-sync.lock` | `hub/lock.py` `WRITER_LOCK` |
| `writer.wake` | `board-sync.wake` | `hub/lock.py` `WRITER_WAKE` |
| `server.json` | `board.json` | `hub/state.py` `FILE` |
| `server.json.lock` | `board.json.lock` | `hub/state.py` `LOCK` |

- Migration: a reader that finds the new name absent and the old one present reads the old one; the
  next write under the lock writes the new name. `writer.wake` and `server.json.lock` are removed
  once migrated; `hub.lock`, `writer.lock` and `server.json` serve the guard of section 4.
- Every reader follows: `board/command.py`, `board/context.py`, `board/key.py`, `board/running.py`,
  `board/start_lines.py`, `board/watch_files.py`, `board/claim.py`, `commands/live.py`,
  `hub/cycle.py`, `hub/feed.py`, `hub/issues_file.py`, `hub/loop.py`, `hub/watch_confirm.py`,
  `hub/watch_lines.py`, `hub/watch_seat.py`, `status/write.py`, `writer/cycle.py`, `writer/loop.py`,
  `writer/record.py`; and the lines that print these names (for instance "refused the key of
  server.json" in `hub/watch_lines.py`).
- `hooks/register.tsx` reads `chantier/server.json` for the Board's keys (lines 8, 159 and the
  "No key could be read from the git folder's chantier/server.json" text at line 1367): it reads
  `board.json`, else `server.json`, and its comments and text name `board.json`;
  `hooks/register.test.tsx` covers both; `just mod`.
- Untouched: `seat.json`, `profiles.json`, `live.json`, `issues.json` and `issues.lock`, the
  watchers' `watch-<project>/<session>.lock` and `.noseat`, `briefs/`.

### 4. An older build alive during the update (A31, A37)

No double is the requirement: an older build (a watcher, a plugin copy, an older checkout's
session) never serves the same surface beside the new Board, so there are never two Boards nor two
planning syncs on one surface. Both directions are covered:

- **New start, old Board running.** `board-forge.lock` is the lock a start takes for the process's
  life ("one surface has one serving process per machine", today `hub.lock`). A start of this build
  also checks the old `hub.lock` and the old `writer.lock`: while an older build's Board holds either,
  it finds a Board running and behaves as today when one runs (it joins it, or refuses with the
  silent-board text, and `board runs another build` leads to the restart offer, `help
  board-restart`, whose `chantier board --restart` stops the old Board through A30's fallback).
- **Old build, new Board running (the reverse case).** An older watcher or start reads only
  `hub.lock`, `writer.lock` and `server.json`, not the new names, and prints only the lines it
  already has. While the new Board runs it keeps those old names in a state where the older build
  starts no Board and no planning sync (for instance by holding the old `hub.lock` and `writer.lock`
  for its life). The older watcher ends with one of its existing end lines, which names the board
  (not the session); the PR quotes the line it prints. The exact means are the Coder's, built only
  on what older builds already read and print. The old files the guard uses are never removed while
  the new Board runs.
- `topics/board-restart.md` (`help board-restart`) says what to do when an older watcher ended with
  that line: the line it printed, quoted, and the step that follows (the session's watcher started
  again on the new build, by the cards' usual start).
- No case leaves a surface with no Board able to start: once no older build runs, a new start takes
  the new locks as above.

### 5. The allow rules (A11, A35, A39)

- chantier's own P10 rules (`commands/allow_samples.py`, `commands/permissions.py`) cover
  `chantier *` and name no command; the rules this concerns are the user's own, written by hand, that
  name `chantier serve`, `chantier webui`, `chantier board serve` or `chantier board webui` (for
  instance `Bash(uvx --from "<root>" chantier serve *)`).
- `commands/permissions.py`: P10 names, beside its "stale chantier rules" (`_stale`, `_advice`), each
  such allow rule in each of the three settings files it reads (`~/.claude/settings.json`,
  `.claude/settings.json`, `.claude/settings.local.json`), with its file and its replacement (the
  same rule with `board` for `serve` and `board serve`, `web` for `webui` and `board webui`).
- `skills/chantier/references/topics/allow-rules.md`: on that P10 line the Chief of Staff names the
  old rules, their files and their replacements in one question; on the one yes it replaces exactly
  those rules in `permissions.allow` of each of the three files that holds one (valid JSON, nothing
  else touched), then runs `$CHANTIER preflight` again and says what P10 says. No yes: nothing
  changes.
- The permission to make that replacement in the three files is written in `AGENTS.md` (its clause
  "on the user's yes, the Chief of Staff adds to `~/.claude/settings.json` the allow rules
  preflight's P10 named and those `issues on` names, and nothing else there" gains "and replaces, in
  `~/.claude/settings.json`, `.claude/settings.json` and `.claude/settings.local.json`, a rule of
  the user's that names `chantier serve`, `chantier webui`, `chantier board serve` or `chantier board
  webui` with the replacement P10 names"), `topics/allow-rules.md` and `chief-of-staff.md` (rule 1,
  "only the P10 allow rules preflight named, merged, nothing else there", says the same for the
  three files).

### 6. The isolated Griller (A18)

The degraded mode is the isolated Griller: no Chief of Staff on this machine. It is in
`skills/chantier/references/topics/griller-offline.md` ("An isolated Griller"), `griller-skill.md`
("Start a watcher, but as an isolated Griller: the seatless one"), `topics/seat.md`,
`topics/watcher.md`, `topics/board.md`, `topics/writer.md`, and in the code
`hub/watch_seatless.py` (`chantier watch --no-seat`, which "tells only the writer's publication
lines"), `hub/watch_lines.py` (`SEATLESS_*`), `board/restart.py` (`SEATED`, `SEATLESS`), the
`--seatless` option, `writer/lines.py` (`HINT`, the `--unpublished` advice) and `writer/surface.py`.
It has two forms, and both keep working with the same behaviour:

- **The seatless Board**: on the user's yes the Griller runs `watch --no-seat`, which starts
  `chantier board --stop-idle --seatless` when none runs; the Griller uses only its planning sync
  (the `sync-*@1` lines); a Chief of Staff's watcher or its `chantier board --seat <id>` takes it
  over (the take-over sends `board.stop`, with A30's fallback).
- **Local, unpublished**: no Board runs (`seat` shows `planning sync: not running` or `stopped`);
  `file`, `triage` and `summary set` take `--unpublished` and write the inbox and the backlog only,
  published once a Board runs.

Afterwards the mode keeps its name, "an isolated Griller" (topic `griller-offline`, option
`--unpublished`, `watch --no-seat`); the server it starts is named "a seatless Chantier Board"
(today "the surface server" a seatless watcher started). In `griller-offline.md`: "No writer runs
(`$CHANTIER seat` shows `writer: not running` or `stopped`)" becomes "The planning sync is not
running (`$CHANTIER seat` shows `planning sync: not running` or `stopped`)"; "start the surface
server (recommended), or continue locally" becomes "start the Chantier Board (recommended), or
continue locally"; "a surface server started later publishes them" becomes "a Chantier Board
started later publishes them"; "its `serve --seat`" becomes "its `board --seat`"; "conflicts by
`help writer`" becomes "`help planning-sync`". The seatless watcher's docstring says "only the
planning sync's publication lines". `test_watch_seatless.py` and the scenario's isolated-Griller
steps still pass, with `board` in place of `serve` and `planning sync:` in place of `writer:` in
what they check.

### 7. The web client (Chantier Web) and the terminal client (Chantier Live)

Read `clients/web/DESIGN.md` first and keep it true.
- `clients/web/index.html` `<title>` and `<h1 id="title">`: "Chantier Web"; `clients/web/js/main.js`
  tab title: `(3) Chantier Web` / `Chantier Web`.
- `clients/web/js/i18n/en.js`, `fr.js`, `en-help.js`, `fr-help.js`: "surface server" and "the board"
  meaning the server say "the Chantier Board"; `chantier serve --restart` says `chantier board
  --restart`; the page itself is "Chantier Web" ("web board", "webUI" follow); "forge hub" says
  "forge reader", "writer" says "planning sync" (the writer page's label included); "CR board"
  (Claude Code's pane) says "Chantier Pane"; "TUI" meaning the terminal client says "Chantier Live".
  `clients/web/js/views/help-topics.js` links the renamed docs pages.
- `clients/tui/screen.py` header `chantier live` becomes `Chantier Live`; `clients/tui/model.py`'s
  newer-version line says "restart Chantier Live"; module docstrings say "Chantier Live, a client of
  the Chantier Board" (`clients/tui/__init__.py`, `clients/__init__.py`).
- A visible change: the PR carries the before and after screenshots by
  `.agents/guidelines/screenshots.guidelines.md` (the page header and tab, the planning sync page,
  Chantier Live's header).

### 8. Chantier Pane (A36)

- `hooks/register.tsx`: `COMMAND = 'chantier-board'` becomes `'chantier-pane'`, so the command is
  `/chantier-pane`, and `/chantier-board` is no longer registered (no old name); `TITLE = 'CR board'`
  becomes `'Chantier Pane'`; `PANE = 'cr-board'` takes the pane's new id (`'chantier-pane'`, or the
  Coder's spelling in the new vocabulary). Its texts follow: the command's description "Show or hide
  the chantier CR board" ("Show or hide Chantier Pane"), "CR board closed.", "CR board opened on the
  machine running this session...", "The CR board could not be placed here.", the header comment at
  line 1. `hooks/register.test.tsx` (its `PANE` fixture) follows; `just mod`.
- Every living text that says "CR board", "the CR pane" or `/chantier-board` (`docs/views.md`,
  `status/figures.py`'s docstring, the cards, the web client's i18n) says "Chantier Pane" and
  `/chantier-pane`.
- The docs say Chantier Pane works only in Claude Code for now (`docs/views.md`'s section, and
  wherever a page offers the pane).
- Its screenshots `docs/board-mod-batch.png`, `board-mod-batch-prs-light.png`,
  `board-mod-waiting-light.png`, `board-mod-merged-light.png` and `board-mod-batch-done.png` (shown by
  `docs/views.md`) are redone with the "Chantier Pane" title; their file names may follow the new
  vocabulary, with every link fixed. The copies in `docs/release-notes/` are history and stay. No
  image shows the username or the home folder.

### 9. The cards, topics, agents, role data and configuration

- `skills/chantier/SKILL.md`, the cards in `skills/chantier/references/` (`chief-of-staff.md`,
  `foreman.md`, `griller.md`, `griller-skill.md`, `issue-griller.md`, `sync-checkout.md`,
  `concepts.md` and any other naming them), the topics (`board.md`, `board-restart.md`,
  `first-turn.md`, `griller-offline.md`, `wakes-forge.md`, `watcher.md`, `watcher-board.md`,
  `seat.md`, `remote-login.md`, `verifier-scratch.md`, `allow-rules*.md` and any other naming
  `serve`, `webui`, `board <action>`, "surface server", "forge hub", "hub" or "writer" for these
  functions, the `writer:` line, `help writer`, "web board", "webUI", "TUI", "CR board" or
  `/chantier-board`), `topics.json`, and the host rows `references/hosts/claude-code.json`,
  `copilot.json`, `t3code.json` (`run-board`: `$CHANTIER board --seat <id>`, `board --restart --seat
  <id>`; "The surface server starts `claude -p`..." becomes "The Chantier Board starts...").
- Help topics (A28): `topics/writer.md` becomes `topics/planning-sync.md` and `topics/writer-off.md`
  becomes `topics/planning-sync-off.md`; their `topics.json` entries are renamed `planning-sync` and
  `planning-sync-off`; every `help writer` and `help writer-off`, in the cards, the CLI's lines
  (`writer/lines.py` and the others that name a topic) and the docs, follows. `help writer` and
  `help writer-off` are refused as unknown topics afterwards. `writer.md`'s heading "The surface's
  writer states" becomes "The planning sync's states". `help sync` (`sync-checkout.md`) does not
  change. Topic names `board`, `board-restart`, `griller-offline`, `wakes-forge`, `watcher-board`
  stay; `board-restart.md` gains the older watcher's end line (section 4).
- `topics/board.md` heading "# The board" becomes "# The Chantier Board", its first sentence "The
  Chantier Board: it serves Chantier Web and the planning files to live clients, runs the planning
  sync and the forge reader."
- `agents/board-griller.md` and `com.github.copilot/agents/chantier-board-griller.agent.md`, changed
  together with identical bodies, their `description:` lines included ("Grills one chantier CR from
  the web board, headless. Started only by the surface server, ..." becomes "Grills one chantier CR
  from Chantier Web, headless. Started only by the Chantier Board, ..."), and their bodies: "the
  Griller of the Chantier Board" (A14), "started by the Chantier Board".
- `skills/chantier/roles.yaml`: `started_by: [surface-server]` becomes `started_by: [board]`, its
  line 6 comment ("user or surface-server") follows, and the board Griller's `description:` (line
  283, the same sentence as the agent files) follows; `roles_data.py` `STARTERS = ("user",
  "board")` and its refusal text ("is not a role, a kind, user or board"); `scripts/roles_check.py`
  if it names the token.
- `config/chantier.defaults.yml` line 214 (`every: 30m # how often the forge hub reads the labelled
  issues while it listens`): "the forge reader"; any other comment there naming the old words
  follows.

### 10. The living docs

- `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `evals/README.md`, `scenario/README.md`,
  `.agents/guidelines/screenshots.guidelines.md`, `docs/*.md` (among them `server-api.md`,
  `planning-folder.md`, `planning-modes.md`, `planning-modes-texts.md`, `use-cases.md`,
  `protective-rules.md`, `agents-and-models.md`, `how-chantier-works-texts.md`,
  `proofs/claude-code.md`, `proofs/copilot.md`, `proofs/t3code.md`, `demo/AGENTS.md`,
  `demo/README.md`): "surface server" becomes "Chantier Board", "web board" becomes "Chantier Web",
  "forge hub" becomes "forge reader", "writer"/"surface's writer" becomes "planning sync", "the CR
  board" becomes "Chantier Pane" and `/chantier-board` becomes `/chantier-pane`, `chantier serve`
  becomes `chantier board`, `chantier webui` becomes `chantier web`, "webUI" and "TUI" meaning the
  clients become "Chantier Web" and "Chantier Live", the `writer:` line becomes the `planning sync:`
  line. "Surface" alone stays where it means the planning surface.
- The pages renamed (A20): `docs/web-board.md` becomes `docs/chantier-web.md` (heading
  "Chantier Web"), the folder `docs/web-board/` becomes `docs/chantier-web/`, `docs/boards.md`
  becomes `docs/views.md` (its sections: "Chantier Pane (Claude Code only, for now)", "Chantier
  Web", "Chantier Live"). Every link to them is fixed (`README.md`, `CONTRIBUTING.md`,
  `docs/agents-and-models.md`, `docs/planning-modes.md`, `docs/proofs/claude-code.md`,
  `docs/server-api.md`, `docs/demo/README.md`, `.agents/guidelines/screenshots.guidelines.md`,
  `scripts/docs_screenshots.py`, `clients/web/js/views/help-topics.js`,
  `tests/test_board_web_menu.py`, `tests/test_card_homes.py`), anchors included
  (`docs/boards.md#the-live-terminal-view` and the like).
- `scripts/docs_screenshots.py`: its paths (`docs/chantier-web/`), its names after the planning sync,
  its texts and the commands it runs (`board`, not `serve`) follow; the screenshots under
  `docs/chantier-web/` are redone with it at the head under test, with the "Chantier Web" header. No
  image shows the username or the home folder.
- The links to `surface-server.svg` (`README.md` line 113, `CONTRIBUTING.md` line 143,
  `docs/web-board.md` line 180, `docs/how-chantier-works-texts.md`) point at `chantier-board.svg`.
- `AGENTS.md`: every mention of the surface server, the forge hub, the writer, `chantier serve`,
  `serve --restart`, `chantier webui`, `chantier/server.json`, `server.json.lock`, `hub.lock`,
  `writer.lock`, `writer.wake`, the ops `writer.sync` and `server.stop`, and the packages `hub/` and
  `writer/` follows; its exception lists ("any but `serve`, `webui`, `watch`, ...") name `board` and
  `web`; the `push` and `login` paragraphs' lists follow; its named git exception "the surface
  server's writer" becomes "the Chantier Board's planning sync"; the journal source "`writer`" it may
  name follows; the allow-rules clause gains the replacement in the three files (section 5).
- `evals/quiz/chief-of-staff/a8-ask-stop-process.json` and
  `floor-10-chief-of-staff-port-held.json`: their expected texts name `chantier board`.
- Not touched (A13): `docs/release-notes/`, `evals/results/`, the eval reports, the CR archives,
  `evals/kit/sandbox-crs/` (frozen).

### 11. The diagrams (A5, A9, A16, A34)

The diagrams are made before the batch, outside this CR: the Chief of Staff starts an Opus sub-agent
(the user's yes names Opus for it) that redesigns them and syncs them with the code, and delivers
them in this CR's `work/diagrams/` folder. The files expected there:
- `chantier-board.svg` and `chantier-board-texts.md`: the replacement of `docs/surface-server.svg`
  and `docs/surface-server-texts.md`, rebuilt and simplified, fewer sentences, the Board with its two
  functions (the forge reader, the planning sync) and its clients (Chantier Web, Chantier Live, any
  API client), what it reads, what it edits, what it never does;
- `how-chantier-works.svg` and `how-chantier-works-texts.md`, and `batch-flow-server.svg`: the new
  names only ("surface server", "web board", "live", "hub", "writer", "CR board" replaced), no
  redesign;
- `planning-modes.svg` (and `planning-modes-texts.md` where it holds them): its three sentences that
  say "the surface server ..." say "the Chantier Board ..."; "surface" stays where it means the
  planning surface; no redesign.

This CR is not ordered into a batch before these files are present in `work/diagrams/`. The CR
places them: `docs/surface-server.svg` and `docs/surface-server-texts.md` are removed, the others
replace their `docs/` namesakes. It checks them against the code at its head: each command, file
name and function the diagrams and their `-texts.md` name exists there under its new name; a fact
that no longer holds is fixed in the diagram in this CR and named in the PR. No image shows the
username or the home folder.

### 12. Tests and the scenario

- `skills/chantier/scripts/cli/tests/test_command_names.py` today forbids `chantier board` (an old
  name of the server's command) and allows the six `board <action>` spellings: it is rewritten to
  forbid the removed names in every living text it reads: `chantier serve`, `$CHANTIER serve`,
  `serve --`, `chantier webui`, `$CHANTIER webui`, `board serve|webui|watch|live|login|logout`,
  `help writer`, the `writer:` line, the pane's old command `/chantier-board` and `'chantier-board'`
  (not the bare `chantier-board`, which `chantier-board.svg` and the `chantier-board-griller` agent
  keep), and the phrases "surface server", "forge hub", "web board", "webUI", "TUI", "CR board" and
  "CR pane". It reads the cards, agents, `AGENTS.md`, `CONTRIBUTING.md`, `README.md`,
  `evals/README.md`, `scenario/README.md`, `docs/**/*.md` outside `release-notes`, `docs/*.svg`,
  `config/` (`chantier.defaults.yml`), `skills/chantier/roles.yaml`, and the web client's `js/` (the
  i18n files and the rest), at the head under test. The allow-rules texts that name the old rules
  P10 replaces (section 5) quote them as the old form, in a way the test admits.
- `test_doc_pages.py` already fails a doc page that names an unregistered command: it catches a
  leftover `chantier serve` or `chantier webui` once they leave the parser.
- A test asserts that `chantier serve`, `chantier webui` and `chantier board serve|webui|live|login|
  logout|watch` are refused (no alias, no fold), that `chantier board --help` shows the server's
  options, and that `help writer` is refused while `help planning-sync` prints.
- `hooks/register.test.tsx`: the pane registers `/chantier-pane` with the title "Chantier Pane" and
  the new id, and no `/chantier-board` command.
- A test of the file migration: with only `hub.lock`, `writer.lock`, `writer.wake`, `server.json`
  (with its old keys `server`, `hub`, `writer`) and `server.json.lock` present and no process
  holding them, a Board start and a reader find the record, and afterwards the five new names exist,
  `board.json` with the new keys.
- A test of the guard (A31, A37), with a faked older build: an old `hub.lock` (or `writer.lock`)
  held by another process makes a start of this build find a Board running and start no planning
  sync; and, while a Board of this build runs, a faked older watcher or start that reads only
  `hub.lock`, `writer.lock` and `server.json` starts no Board and no planning sync and ends.
- A test of `STATUS.json`'s `services` (A33, A38): `hooks/register.test.tsx` reads the new keys,
  and, from an index holding only `services.server`, `.hub`, `.writer`, the old ones, and the file is
  left as it was; a CLI write of `STATUS.json` (`status/write.py`) holds the new keys only.
- A test of the journal's old `source` values: a journal holding lines with `source` `hub` and
  `writer` is still read and told by the watcher and `status`; new lines carry the new values.
- A test of `board.stop` (A30): the new Board stops on `board.stop` after its planning sync's last
  cycle and refuses `server.stop` as unknown; against a faked old Board that refuses `board.stop` as
  unknown, `chantier board --restart` sends `server.stop`, the old Board stops, and the new one
  serves; against a Board that refuses `board.stop` for another reason (a client's command running),
  no fallback is sent and the refusal is printed as is.
- A test of P10's replacement advice (A39): rules naming `chantier serve`, `chantier webui`,
  `chantier board serve` and `chantier board webui`, spread over the three settings files, are each
  named with their file and replacement.
- The `role_data` test of `started_by: [board]` (`test_roles_data.py`).
- The tests that build argv, import the renamed packages or check printed lines follow
  (`test_serve_webui.py`, `test_surface_server.py`, `test_board*.py`, `test_watch_*.py`,
  `test_launcher.py`, `test_launch_modes.py`, `test_remote_cli.py`, `test_command_folds.py`,
  `test_newer_data.py`, `test_writer_*.py`, `test_forge_hub.py`, `test_help_*.py`,
  `test_brief_bytes.py`, `test_plugin_files.py`, `test_file_watch.py`, `test_access.py`,
  `test_surface_writes.py`); file names follow the new vocabulary. `just test` stays within its time
  budget; `test_brief_bytes.py`'s budgets are not raised beyond what `planning sync:` (longer than
  `writer:`) needs, and any raise is named in the PR.
- `scenario/run_scenario.py`: every `serve`, `webui`, `writer:`, package, op and file name follows;
  it passes the long gate.

## Out of scope

- Renaming `chantier live`, `watch`, `login`, `logout`, the `board-griller` role or agent, the
  journal line types, the clients' `User-Agent` words, `chantier sync now`, the `help sync` topic.
- Making Chantier Pane work outside Claude Code.
- Making the diagrams: done before the batch (A34); this CR places and checks them.
- A new line in an older build: an older watcher only prints the lines it already has (A37).
- History: release notes (their `board-mod-*.png` copies included), CR archives, eval results and
  reports, the frozen sandbox CRs; a journal file already written is never rewritten.
- The items `docs-sphinx-rtd`, `surface-getting-started`, `docs-style-guide`, `shortcut-commands`,
  `card-inventory-open-rows` and `server-foreman`: not changed here; this CR lands first, and they
  are re-read against the new names when they are specified.
- Any behaviour change of the Board, its clients, the pane or the isolated Griller beyond the names,
  the removal of the `board` group, the migrations, the older-build guard and P10's replacement
  advice.
- The release itself (the rename is a breaking change of the CLI, the API and the pane's command;
  the release notes are the release's).

## Evidence

- `just check` green on Linux, macOS and Windows, among it the tests of section 12 read at the head
  under test; `just mod` green (`hooks/` and `types/` changed).
- The long gate `just scenario (ubuntu-latest)` green at the PR's head, and `chantier gate <cr>
  scenario` run locally on Windows before the PR is called ready to merge.
- `git grep -i "surface server"`, `git grep -i "forge hub"`, `git grep -i "web board"`,
  `git grep -i "CR board"`, `git grep -i "CR pane"`, `git grep -w "webUI"`, `git grep -w "TUI"`,
  `git grep -e "/chantier-board" -e "'chantier-board'"` and
  `git grep -E "chantier (serve|webui)|\\$CHANTIER (serve|webui)|board (serve|webui|watch|live|login|logout)\\b|help writer"`
  return nothing outside `docs/release-notes/`, `evals/results/`, the eval reports, the archives,
  `test_command_names.py` itself and the places that name old names on purpose (the migration's
  readers of section 3, `board/running.py`'s `find_pid`, the `server.stop` fallback sender, the
  journal's old `source` values, P10's matcher and the allow-rules texts of section 5, and their
  tests); each such place is named in the PR. No package of the CLI is named `hub` or `writer`.
- On a surface holding only the old-named files, `chantier board --seat <id>` starts, Chantier Web
  opens with the same key, and the git folder holds `board.json` (new keys), `board.json.lock`,
  `board-forge.lock`, `board-sync.lock` and `board-sync.wake`.
- Against an older build: the faked-old-Board and faked-old-watcher tests of section 12, plus one run
  by hand named in the PR (an older build's Board running, then `chantier board --restart` from this
  build: it stops the old Board through the `server.stop` fallback and serves on the new build; an
  older build's watcher alive meanwhile starts no Board and no planning sync and ends with one of its
  existing end lines, quoted in the PR and in `help board-restart`).
- The isolated Griller: `watch --no-seat` on a surface with no seat starts a seatless Chantier Board
  (`board --stop-idle --seatless` in its argv), the `sync-*@1` lines reach it, a Chief of Staff's
  `board --seat <id>` takes it over, and with no Board `seat` prints `planning sync: not running` and
  `--unpublished` writes pass (scenario and `test_watch_seatless.py`).
- In Claude Code, `/chantier-pane` opens and closes the pane titled "Chantier Pane", and
  `/chantier-board` is unknown; right after the update, on a `STATUS.json` still holding the old
  `services` keys, the pane shows the services.
- Before and after screenshots of Chantier Web's header and tab, its planning sync page, Chantier
  Live's header and Chantier Pane's title in the PR; the redone `docs/chantier-web/` and
  `board-mod-*` screenshots and the four placed diagrams rendered in the PR, with the check of
  section 11.

## Open questions for the Chief of Staff

None.
