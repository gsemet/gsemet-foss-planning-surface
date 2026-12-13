# Name the server Chantier Board, its clients Chantier Web and Live

## Goal

Today one process has four names ("the surface server", "the board", "the forge hub", "the writer"),
and "board" also means the web page. The user wants one vocabulary, everywhere it is living text:

- **Chantier Board**: the server, the one process per planning surface and machine that holds
  everyone's state (record, planning folder, journal, the forge reads, the publishing of the plan).
  It is what is started, restarted and replaced. Command: `chantier board`.
- **Chantier Web**: the page in the browser, a client of the Board. Command: `chantier web`.
- **Chantier Live**: the terminal client, a client of the Board. Command: `chantier live`
  (unchanged).

"Surface" alone means only the planning surface (the repository). The commands are renamed with
no backward compatibility: no alias, no old name accepted. The Board's files in the git folder are
renamed too, but their old names are read and migrated (a data migration).

## Decisions (from `02-answers.md`)

| # | Decision |
|---|---|
| A1, A2 | The server is "the Chantier Board"; no other name (Grue, Blackboard, Whiteboard, Share board, Baraque set aside). |
| A3 | The clients are "Chantier Web" (browser page) and "Chantier Live" (terminal). |
| A4, A8, A10 | `serve` becomes `chantier board`, `webui` becomes `chantier web`, `live` stays. No alias, no old name kept; every card and text migrated. (A4's "unchanged for now" is superseded by A8 and A10.) |
| A5 | `docs/surface-server.svg`, `docs/how-chantier-works.svg` and `docs/batch-flow-server.svg` are in scope. "Surface" alone stays only where it means the planning surface (as in `planning-modes.svg`). |
| A6 | "Surface server" disappears everywhere: write "Chantier Board". |
| A7 | "Forge hub" and "writer" are removed from the pages for people ("the Board reads the forge", "the Board syncs the planning"). The names stay in the code (modules `hub/`, `writer/`, identifiers, protocol names). |
| A9, A16 | `docs/surface-server.svg` is renamed `docs/chantier-board.svg`, rebuilt (not patched) and simplified, with fewer sentences; the other two diagrams take the new names. The redesign and the sync with the code are done by an Opus sub-agent: the user's yes names Opus for this work. |
| A11 | Allow rules in `~/.claude/settings.json` that name the old commands: the Chief of Staff sees them, proposes the new ones, replaces them on the user's yes, and touches nothing else. |
| A12, A17 | The Board's files in the git folder are renamed: `hub.lock` becomes `board-hub.lock`, `writer.lock` becomes `board-writer.lock` (the `board-*.lock` pattern); the code reads the old names and migrates to the new ones. |
| A13 | History is not touched: published release notes, CR archives, eval reports and results keep the old names. Only living texts change. |
| A14 | The board's Griller keeps its name and its `board-griller` agent; the text says "the Griller of the Chantier Board". |
| A15 | One CR, P1. |
| A18 | The degraded mode in which a Griller uses only the Board's publishing keeps working through the rename and stays named (below, "The isolated Griller"). |

## What changes, area by area

### 1. The commands (CLI)

- `skills/chantier/scripts/cli/src/chantier/declare/serve.py`: the command registered as `serve`
  is registered as `board`, with the same handler (`chantier.board.command:board`) and every option
  (`--host`, `--port`, `--seat`, `--clock`, `--ui`, `--new-key`, `--stop-idle`, `--seatless`,
  `--forge-always`, `--restart`). Its help text says "the Chantier Board" and "Chantier Web" for the
  page. The module may be renamed; that is the Coder's call.
- `declare/webui.py` and `commands/webui.py`: `webui` becomes `web`; its help says "print Chantier
  Web's link, with its key; start the Chantier Board, detached, when none runs (...)". Its lines
  (`STOPS_IDLE` "(webui started it)", `NOT_STARTED` "webui: ... run {cli} serve ...") say `web` and
  `board`.
- The existing `board` group (`declare/board.py`: `board serve`, `board webui`, `board live`,
  `board login`, `board logout`, `board watch`) collides with the new `chantier board`: see open
  question Q1. Whatever its answer, `serve`, `webui`, `board serve` and `board webui` are no longer
  accepted anywhere, and the `FOLDS` entries `("serve", "board serve")` and `("webui", "board
  webui")` in `near_misses.py` go.
- Every place that spawns or names the server command uses `board`:
  - `hub/feed.py` `serve_argv` (the watcher's start: `board --seat <id> --stop-idle`, or
    `board --stop-idle --seatless`) and its docstring;
  - `commands/webui.py` `board.spawn([... , "serve", "--stop-idle"], ...)`;
  - `cli.py` (`if args.cmd != "serve"` and the imports of `serve`, `webui`);
  - `core/remote_wire.py` `NEVER_REMOTE` (`"serve"`, `"webui"` become `"board"`, `"web"`);
  - `launcher.py` `_holder`: a held process whose subcommand is `board` with `--stop-idle` and no
    `--seat` reads `(started by web)`; a seatless one (`--seatless`) is told apart as the seatless
    Board (see "The isolated Griller").
- `board/running.py` `find_pid` keeps matching a process of an older build (`serve`, and the even
  older `board`), since that is detecting a process, not accepting a command name; its docstring
  and the `silent_text` sentence ("then run serve again") say `chantier board`.
- `board/restart.py`, `board/start_lines.py`, `board/claim.py`, `board/options.py`,
  `board/static.py`, `board/api/ops.py`, `board/key_page.py`, `clients/remote.py`,
  `commands/live.py`, `commands/login.py`, `declare/remote.py`, `declare/watch.py`,
  `declare/live.py`, `playbook/board_check.py`, `playbook/layers.py`, `hub/lock.py`,
  `hub/state.py`, `hub/watch_lines.py`, `hub/loop.py`, `writer/lines.py`, `core/newer_data.py`,
  `__init__.py`: every printed line, refusal and help text that names `serve`, `webui` or "the
  surface server" says `board`, `web` and "the Chantier Board". Among them the newer-data refusals
  quoted in `AGENTS.md`:
  `refused: data written by a newer chantier; this board (<running>) is read-only until it is restarted on the newer build (chantier board --restart)`
  and the `cli.run` one (`chantier board --restart there`).
- The excluded-command lists of `cli.run` and of a profile (`login`) name `board` and `web` in
  place of `serve` and `webui`, wherever they are printed or documented.
- Not renamed (A7: names stay in the code): the modules `board/`, `hub/`, `writer/`; the API ops
  and topics (`server.stop`, `writer.sync`, `board.get`, the `board` topic); the journal line types
  (`sync-*@1`, `arrived@1`, `board@1`, `config@1`); the `server` and `writer` entries inside the
  server record; the clients' `User-Agent` words (`chantier-live`, `chantier-watch`,
  `chantier-remote`).

### 2. The Board's files in the git folder (data migration)

- `hub/lock.py`: `LOCK = "hub.lock"` becomes `"board-hub.lock"`, `WRITER_LOCK = "writer.lock"`
  becomes `"board-writer.lock"`.
- `server.json`, `server.json.lock` (`hub/state.py` `FILE`, `LOCK`) and `writer.wake`
  (`hub/lock.py` `WRITER_WAKE`): renamed per open question Q2.
- Migration: a reader that finds the new name absent and the old one present reads the old one; the
  next write under the lock writes the new name and removes the old one. A start of the Board must
  never yield two serving processes on one surface: while an older build's Board holds the old
  `hub.lock`, a start of this build finds it held and behaves as today when a board already runs
  (it joins it, or refuses with the silent-board text, and `board runs another build` leads to the
  restart offer, `help board-restart`). The same holds for the old `writer.lock`.
- Every reader of these files follows: `board/command.py`, `board/context.py`, `board/key.py`,
  `board/running.py`, `board/start_lines.py`, `board/watch_files.py`, `board/claim.py`,
  `commands/live.py`, `hub/cycle.py`, `hub/feed.py`, `hub/issues_file.py`, `hub/loop.py`,
  `hub/watch_confirm.py`, `hub/watch_lines.py`, `hub/watch_seat.py`, `status/write.py`,
  `writer/cycle.py`, `writer/loop.py`, `writer/record.py`.
- `hooks/register.tsx` reads `chantier/server.json` for the Board's keys: it reads the new name,
  else the old one; `hooks/register.test.tsx` covers both. `just mod` passes before the PR (the
  agent runs it itself; one that cannot stops and says so).
- Untouched: `seat.json`, `profiles.json`, `live.json`, `issues.json` and `issues.lock`, the
  watchers' `watch-<project>/<session>.lock` and `.noseat`, `briefs/`.

### 3. The allow rules (A11)

- Today P10's own rules (`commands/allow_samples.py`, `commands/permissions.py`) cover
  `chantier *` and name no `serve` or `webui`; a rule in the user's settings that names an old
  command (for instance `Bash(uvx --from "<root>" chantier serve *)`) is one the user or an earlier
  session wrote.
- `commands/permissions.py`: P10 reports, beside its "stale chantier rules" (`_stale`, `_advice`),
  each allow rule of the user's settings files that names `chantier serve` or `chantier webui`, with
  its replacement (the same rule with `board` or `web`).
- `skills/chantier/references/topics/allow-rules.md` (or `allow-rules-more.md`): on that P10 line
  the Chief of Staff names the old rules and the new ones in one question; on the yes it replaces
  exactly those rules in `permissions.allow` (valid JSON, nothing else touched), then runs
  `$CHANTIER preflight` again and says what P10 says. No yes: nothing changes.
- `AGENTS.md`'s clause "on the user's yes, the Chief of Staff adds to `~/.claude/settings.json` the
  allow rules preflight's P10 named and those `issues on` names, and nothing else there" gains "and
  replaces there the rules naming an old command that P10 names"; `chief-of-staff.md` rule 1
  ("only the P10 allow rules preflight named, merged, nothing else there") says the same.

### 4. The isolated Griller (A18)

The degraded mode is the isolated Griller: no Chief of Staff on this machine. It is in
`skills/chantier/references/topics/griller-offline.md` ("An isolated Griller"), `griller-skill.md`
(line "Start a watcher, but as an isolated Griller: the seatless one"), `topics/seat.md`,
`topics/watcher.md`, `topics/board.md`, `topics/writer.md`, and in the code
`hub/watch_seatless.py` (`chantier watch --no-seat`, which "tells only the writer's publication
lines"), `hub/watch_lines.py` (`SEATLESS_*`), `board/restart.py` (`SEATED`, `SEATLESS`), the
`--seatless` option, `writer/lines.py` (`HINT`, the `--unpublished` advice) and `writer/surface.py`.
It has two forms, and both keep working with the same behaviour:

- **The seatless Board**: on the user's yes the Griller runs `watch --no-seat`, which starts
  `chantier board --stop-idle --seatless` when none runs; the Griller uses only its publishing (the
  `sync-*@1` lines); a Chief of Staff's watcher or its `chantier board --seat <id>` takes it over.
- **Local, unpublished**: no Board runs; `file`, `triage` and `summary set` take `--unpublished`
  and write the inbox and the backlog only, published once a Board runs.

Afterwards the mode keeps its name, "an isolated Griller" (topic `griller-offline`, option
`--unpublished`, `watch --no-seat`); the server it starts is named "a seatless Chantier Board"
(today "the surface server" a seatless watcher started); "a writer publishes" becomes "the Board
publishes"; "start the surface server (recommended), or continue locally" in "The offer" becomes
"start the Chantier Board (recommended), or continue locally"; "a surface server started later
publishes them" becomes "a Chantier Board started later publishes them". The `seat` output words
(`writer: not running`, `stopped`) are per open question Q3. `test_watch_seatless.py` and the
scenario's isolated-Griller steps still pass, with `board` in place of `serve` in the argv they
check.

### 5. The web client (Chantier Web) and the terminal client (Chantier Live)

Read `clients/web/DESIGN.md` first and keep it true.
- `clients/web/index.html` `<title>` and `<h1 id="title">`: "Chantier Web"; `clients/web/js/main.js`
  tab title: `(3) Chantier Web` / `Chantier Web`.
- `clients/web/js/i18n/en.js`, `fr.js`, `en-help.js`: "surface server" and "the board" meaning the
  server say "the Chantier Board"; `chantier serve --restart` says `chantier board --restart`; the
  page itself is "Chantier Web"; the forge hub and the writer named to the user become "the Board
  reads the forge" and "the Board publishes the planning" (A7). The writer page's own label is the
  designer's choice within DESIGN.md.
- `clients/tui/screen.py` header `chantier live` becomes `Chantier Live`; `clients/tui/model.py`'s
  newer-version line says "restart Chantier Live"; module docstrings say "Chantier Live, a client of
  the Chantier Board" (`clients/tui/__init__.py`, `clients/__init__.py`).
- A visible change: the PR carries the before and after screenshots by
  `.agents/guidelines/screenshots.guidelines.md` (the page header and tab, `chantier live`'s header).

### 6. The cards, topics, agents and role data

- `skills/chantier/SKILL.md`, the cards in `skills/chantier/references/` (`chief-of-staff.md`,
  `griller.md`, `griller-skill.md`, `sync-checkout.md`, `concepts.md` where it names the server),
  the topics (`board.md`, `board-restart.md`, `first-turn.md`, `griller-offline.md`, `writer.md`,
  `remote-login.md`, `verifier-scratch.md`, `watcher.md`, `seat.md`, and any other naming
  `serve`, `webui` or "surface server"), `topics.json` (topic lines naming them), and the host rows
  `references/hosts/claude-code.json`, `copilot.json`, `t3code.json` (`run-board`:
  `$CHANTIER board --seat <id>`, `board --restart --seat <id>`; "The surface server starts `claude
  -p`..." becomes "The Chantier Board starts..."). Topic names (`board`, `board-restart`, `writer`,
  `griller-offline`) do not change.
- `topics/board.md` heading "# The board" becomes "# The Chantier Board", its first sentence "The
  Chantier Board: it serves Chantier Web, the planning files to live clients, publishes the
  planning surface and reads the forge."
- `agents/board-griller.md` and `com.github.copilot/agents/chantier-board-griller.agent.md`, changed
  together with identical bodies: "the Griller of the Chantier Board" (A14), "started by the Chantier
  Board".
- `skills/chantier/roles.yaml`: `started_by: [surface-server]` and the comment on line 6, and
  `roles_data.py` `STARTERS` and its refusal text: per open question Q4. `commands:` lists naming
  `board watch` follow Q1's answer.
- Whether the cards, the help topics and `AGENTS.md` keep "forge hub" and "writer" as names: open
  question Q5. The examples above use "the Board reads the forge" / "the Board publishes".

### 7. The living docs

- `README.md`, `CONTRIBUTING.md`, `AGENTS.md`, `evals/README.md`, `scenario/README.md`,
  `docs/*.md` (among them `boards.md`, `web-board.md`, `server-api.md`, `planning-folder.md`,
  `planning-modes.md`, `planning-modes-texts.md`, `use-cases.md`, `protective-rules.md`,
  `how-chantier-works-texts.md`, `proofs/claude-code.md`, `proofs/copilot.md`, `proofs/t3code.md`,
  `demo/AGENTS.md`, `demo/README.md`): "surface server" becomes "Chantier Board", "web board"
  becomes "Chantier Web", `chantier serve` becomes `chantier board`, `chantier webui` becomes
  `chantier web`, "webUI" and "TUI" meaning the clients become "Chantier Web" and "Chantier Live";
  in the pages for people, the forge hub and the writer are said as what the Board does (A7).
  "Surface" alone stays where it means the planning surface. The links to `surface-server.svg`
  (`README.md` line 113, `CONTRIBUTING.md` line 143, `docs/web-board.md` line 180,
  `docs/how-chantier-works-texts.md`) point at `chantier-board.svg`.
- `AGENTS.md`: every mention of the surface server, `chantier serve`, `serve --restart`,
  `chantier webui`, `hub.lock`, `writer.lock` (and the files of Q2) follows; its exception lists
  ("any but `serve`, `webui`, `watch`, ...") name `board` and `web`; the `push` paragraph's "refused
  like `gate`" and the `login` paragraph's excluded list follow.
- `evals/quiz/chief-of-staff/a8-ask-stop-process.json` and
  `floor-10-chief-of-staff-port-held.json`: their expected texts name `chantier board`.
- Not touched (A13): `docs/release-notes/`, `evals/results/`, the eval reports, the CR archives,
  `evals/kit/sandbox-crs/` (frozen).

### 8. The diagrams (A5, A9, A16)

Done by an Opus sub-agent (the user's yes for this work), which reads the code under test to keep
each drawn fact true:
- `docs/surface-server.svg` and `docs/surface-server-texts.md` are removed; `docs/chantier-board.svg`
  and `docs/chantier-board-texts.md` replace them, rebuilt from scratch and simplified: fewer
  sentences, the Board and its two clients (Chantier Web, Chantier Live) plus any API client, what
  it reads, what it edits, what it never does; no "forge hub" or "writer" box names (A7: "reads the
  forge", "publishes the planning").
- `docs/how-chantier-works.svg` (+ `-texts.md`) and `docs/batch-flow-server.svg`: the new names
  only ("surface server", "web board", "live", "hub", "writer" replaced), no redesign.
- `docs/planning-modes.svg` keeps "surface" where it means the planning surface.
- No image shows the username or the home folder.

### 9. Tests and the scenario

- `skills/chantier/scripts/cli/tests/test_command_names.py` today forbids `chantier board` (an old
  name of the server's command) and allows the six `board <action>` spellings: it is rewritten to
  forbid the removed names in every living text it reads (`chantier serve`, `$CHANTIER serve`,
  `serve --`, `chantier webui`, `$CHANTIER webui`, `board serve`, `board webui`, and the phrase
  "surface server") in the cards, agents, `AGENTS.md`, `CONTRIBUTING.md`, `README.md`,
  `evals/README.md`, `scenario/README.md`, `docs/**/*.md` outside `release-notes`, and the web
  client's i18n files, read at the head under test.
- `test_doc_pages.py` already fails a doc page that names an unregistered command: it catches a
  leftover `chantier serve` or `chantier webui` once those are gone from the parser.
- A test asserts that `chantier serve`, `chantier webui`, `chantier board serve` and
  `chantier board webui` are refused as unknown commands (no alias), and that `chantier board
  --help` shows the server's options.
- A test of the migration: with only `hub.lock`, `writer.lock` and `server.json` present, a Board
  start and a reader find the record, and the new names exist afterwards, the old ones gone; an old
  `hub.lock` held by another process makes a start find a Board running.
- A test of P10's replacement advice for an allow rule naming `chantier serve`.
- The tests that build argv or check printed lines follow (`test_serve_webui.py`,
  `test_surface_server.py`, `test_board*.py`, `test_watch_*.py`, `test_launcher.py`,
  `test_launch_modes.py`, `test_remote_cli.py`, `test_roles_data.py`, `test_command_folds.py`,
  `test_newer_data.py`, `test_writer_*.py`, `test_forge_hub.py`, `test_help_*.py`,
  `test_brief_bytes.py`, `test_plugin_files.py`, `test_file_watch.py`, `test_access.py`); file names
  may follow the new vocabulary. `just test` stays within its time budget; `test_brief_bytes.py`'s
  budgets are not raised (the new words are no longer than the old ones).
- `scenario/run_scenario.py`: every `serve`, `webui` and file name follows; it passes the long gate.

## Out of scope

- Renaming `chantier live`, `watch`, `login`, `logout` (beyond Q1's answer), the help topic names,
  the `board-griller` role or agent, the Python modules, the API ops and topics, the journal line
  types and the clients' `User-Agent` words.
- History: release notes, CR archives, eval results and reports, the frozen sandbox CRs.
- Any behaviour change of the Board, its clients or the isolated Griller beyond the names, the file
  migration and P10's replacement advice.
- The release itself (the rename is a breaking change of the CLI; the release notes are the
  release's).

## Evidence

- `just check` green on Linux, macOS and Windows, among it the tests of section 9 read at the head
  under test; `just mod` green (hooks changed).
- The long gate `just scenario (ubuntu-latest)` green at the PR's head, and `chantier gate <cr>
  scenario` run locally on Windows before the PR is called ready to merge.
- `git grep -i "surface server"` and `git grep -E "chantier (serve|webui)|\\$CHANTIER (serve|webui)"`
  outside `docs/release-notes/`, `evals/results/`, the eval reports and the archives return nothing
  (asserted by `test_command_names.py`).
- On a surface holding only old-named files (`hub.lock`, `writer.lock`, `server.json`), `chantier
  board --seat <id>` starts, Chantier Web opens with the same key, and the git folder then holds
  the new names only.
- The isolated Griller: `watch --no-seat` on a surface with no seat starts a seatless Chantier Board
  (`board --stop-idle --seatless` in its argv), the `sync-*@1` lines reach it, and a Chief of
  Staff's `board --seat <id>` takes it over (scenario and `test_watch_seatless.py`).
- Before and after screenshots of Chantier Web's header and tab and of Chantier Live's header in the
  PR; the three diagrams rendered in the PR.

## Open questions for the Chief of Staff

1. **The existing `board` group.** `chantier board` already exists as a group (`board serve`,
   `board webui`, `board live`, `board login`, `board logout`, `board watch`, `declare/board.py`,
   added by `c456cb31`), and `roles.yaml` lists `board watch` among the Foreman's commands; a test
   (`test_command_names.py`) forbids `chantier board` as the server's old name (renamed to `serve`
   in `f7171e1f`). With `chantier board` now the server, which shape? (a) the group goes: `chantier
   board` is the server command, `live`, `login`, `logout`, `watch` stay top-level only, `board
   watch` in `roles.yaml` becomes `watch` (recommended: "no old name kept" and one meaning per
   word); (b) `chantier board` with no action serves and keeps `board web`, `board live`, `board
   login`, `board logout`, `board watch` as actions.
2. **`server.json`, `server.json.lock` and `writer.wake`.** A12 renames the Board's files; A17
   names only the two locks. New names for these three: `board.json`, `board.json.lock` and
   `board-writer.wake`, or kept as they are?
3. **The `writer:` word in printed lines** (`seat`, `status`, P13, `sync`: `writer: not running`,
   `stopped`, `conflict`...), which the agents read: kept as is (a code name, A7), or reworded (for
   instance `board publishing: not running`)?
4. **`started_by: [surface-server]`** in `roles.yaml` and `roles_data.py`'s `STARTERS`: renamed to
   `board` (A6, "everywhere") or kept as a data token (A7, "names stay in the code")?
5. **"Forge hub" and "writer" in the cards, help topics and `AGENTS.md`**: A7 removes them from the
   pages for people. Do the agents' texts drop them too ("the Board reads the forge", "the Board
   publishes"), or keep them as names of the Board's two functions?
6. **The docs screenshots** under `docs/web-board/` show the old header "chantier board": regenerated
   with `scripts/docs_screenshots.py` in this CR, or left until the next screenshot refresh? And are
   `docs/web-board.md` and `docs/boards.md` renamed (for instance `docs/chantier-web.md`)?
