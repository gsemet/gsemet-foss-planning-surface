# Investigation CR-637 (read only; counts from `git grep` at base, outside release-notes and evals/results)

## Scale
- Old words in living text: "surface server" 71 files/137 lines; "forge hub" 58/113; "web board" 40/68; "CR board" 11/26; "webUI" 35/82; "TUI" 34/85; `chantier serve` 61/103; `chantier webui` 17/18; `writer:` 43/124; `server.json` 42/109; the lock names 20/36; `server.stop` 14/27; `writer.sync` 13/20; `chantier-board` 21/37 (some stay: svg, griller agent).
- Code: package `hub/` (41 modules) imported by 144 files, `writer/` (14 modules) by 28; tests: 135 of 263 files mention hub or writer. No packaging entry lists them (`pyproject.toml`, `hatch_build.py` hold none): the package rename is imports and paths only.
- Diagrams are already in `work/diagrams/` (5 svg + 3 texts + NOTES.md): spec's precondition met. NOTES.md says: README, CONTRIBUTING and `docs/web-board.md` name the old svg; CONTRIBUTING says "three jobs", now two functions.

## Entry points and the smallest change (order that keeps the tree green)
1. Mechanical renames with `git mv` + import rewrite, one commit each: `writer/` -> planning-sync package; `hub/` -> one new name (suggest `forge/`? it holds journal, watchers, issues too, so a neutral name such as `feed`/`events` is the Coder's call, spec says one name, no restructuring); `board/writer_api.py`, `commands/writer_line.py`, `hub/board_text.py`, `hub/sync_text.py`; web files `css/writer.css`, `js/ui/writer*.js` (+ `#writer-side`, `#writer-phone`, `tokens.css`, `main.js` lines 23-39, DESIGN.md); docs/topics renames (`topics/writer*.md` -> `planning-sync*.md`, `topics.json`).
2. Commands: `declare/serve.py` -> `board`, `declare/webui.py`+`commands/webui.py` -> `web`; `declare/board.py` stops being a group but keeps the `add_also` fold-epilog job (HOSTS, FOLDS in `near_misses.py`, 6 entries go; `cli.py` has 3 FOLDS uses and the `sub.choices["board"]._actions` help grouping; `test_command_folds.py` 7 uses). Also `hub/feed.py serve_argv`, `core/remote_wire.py NEVER_REMOTE`, `launcher.py _holder`, `roles.yaml` Foreman `commands:`, `board/running.py` (keep old-build matching).
3. Data layer constants in `hub/lock.py` (LOCK, WRITER_LOCK, WRITER_WAKE) and `hub/state.py` (FILE, LOCK, keys `SERVER, HUB, WRITER`): add one migration helper (read new else old; write new; remove `writer.wake`/`server.json.lock` once migrated), used by the ~19 readers listed in spec section 3. Write once in `state.py`/`lock.py`; readers then change only constant names.
4. Guard (section 4): the new Board additionally holds old `hub.lock` and `writer.lock` for its life, and a new start also tries them. Built only on what old builds read (they read `hub.lock`, `writer.lock`, `server.json`). The old `server.json` should also stay valid enough for an old watcher to see a live Board and end with its existing line.
5. API: `writer.sync` and `writer` field -> planning-sync name; `server.stop` -> `board.stop` in `board/api/ops.py`, `protocol.json`, `scripts/protocol_schema.py`, `docs/server-api.md`, web client and TUI; sender fallback in `board/restart.py` and the take-over (send `server.stop` once on "unknown op").
6. Journal sources: `hub/journal.py SOURCES`, `hub/schemas*.py`, `scripts/journal_schemas.py` accept old and new, writers emit new.
7. STATUS.json `services` keys: `status/write.py services_view`, `types/index.d.ts`, `hooks/register.tsx` (COMMAND/TITLE/PANE, servicesWords, line 1163 keys read, `server.json` at lines 8, 159, ~1367), `register.test.tsx`; `just mod`.
8. Text sweep: `writer:` line -> `planning sync:` (`writer/lines.py`, status, seat, preflight P13, sync), i18n (en/fr/help), TUI header, cards, topics, host rows, agents (both hosts identical), roles.yaml/roles_data STARTERS, defaults.yml line 214, docs, AGENTS.md, evals/quiz two JSON files, scenario/run_scenario.py.
9. P10: `commands/permissions.py` (`_stale`, `_advice`) + `allow-rules.md`, `chief-of-staff.md`, `AGENTS.md` clause.
10. Docs renames (`web-board.md` -> `chantier-web.md`, folder, `boards.md` -> `views.md`), links (list in spec 10), place diagrams, delete `surface-server.svg/-texts.md`, redo screenshots.
11. Tests per spec 12; rewrite `test_command_names.py` (70 lines today, forbids `chantier board`: it inverts).

## Risks
- Name collision: `board` already means the API topic `board`, `board.get`, `board/` package (Board code) and the Griller (`board-griller`); the new command `board` must not be confused in `near_misses` / `help --for` / `roles.yaml` `commands:` matching (`board watch` -> `watch`). Check `test_help_*`, `test_roles_data`, `test_command_folds`.
- Substring traps in sweeps: `chantier-board` stays for `chantier-board.svg` and `chantier-board-griller`; `sync-*@1` and `help sync`, `chantier sync now`, uv's `sync pending:` stay; "writer" appears for unrelated things (journal writer, file writers, `status/write.py`); "hub" in "GitHub"; "TUI" inside words. Use word-bounded, reviewed replacements, not blind sed.
- Old-value derivations: `test_brief_bytes.py` budgets (`planning sync:` longer than `writer:`; card edits change brief sizes: every brief budget); the `hub.lock` etc. names also in `scenario/run_scenario.py`, `commands/seat.py`, `status/figures.py`, evals quiz; `server.json` in 42 files incl. hooks and docs; `server.stop` in AGENTS.md read-only list.
- Windows: file locks cannot be renamed while held; migration must run only when no process holds them (spec test says so); guard of holding the old locks plus new ones needs two OS locks per process (the old `writer.lock` holder today is the writer thread, so the Board must take it at start whether or not the planning sync runs, else an old watcher would start a writer; real behaviour change to check against `board/command.py`).
- `docs_screenshots.py` needs a running board to redo screenshots; AGENTS.md says no image shows username/home folder.
- The dev-mode restart trigger in AGENTS.md and `topics/board-restart.md` names packages; after the rename `board-restart` triggers must list the new package names.
- Test time budget (`just test` +30 s max): the new migration, guard, board.stop and fallback tests must use in-process fakes.
- Size: one P1 CR of several hundred files; the Coder should commit in the order above so each commit passes `just check-changed`.

## Questions only the user can answer
None blocking. The spec leaves the new `hub/` package name to the Coder; AGENTS.md also needs a decision on whether it quotes `board.json` while an old `server.json` still exists (the spec says rename).

## Evidence plan
Kind: rename, mixed code/docs/UI; visible parts exist.
- Screenshots per `.agents/guidelines/screenshots.guidelines.md` (read it before): Chantier Web header and tab, planning sync page, Chantier Live header (`--once` output), Chantier Pane title (`docs/board-mod-*.png`), before (base head) and after; redo `docs/chantier-web/` via `scripts/docs_screenshots.py`.
- Command output: `chantier board --help`, refusals of `serve`/`webui`/`board serve`, `help writer` refused vs `help planning-sync`, `seat` printing `planning sync:`.
- The `git grep` list of the spec's Evidence section, outputs pasted in the PR with each allowed place named.
- Migration: a listing of the git folder before and after a start on old-named files.
- Old-build run by hand (old Board running, then `board --restart`; old watcher's end line quoted).
- Tests: `just check-changed`, `just mod`, scenario gate (Windows locally too).
- Cannot be shown: `/chantier-pane` in Claude Code inside this headless setup unless a live Claude Code session is available; the old watcher's end line needs an older checkout (e.g. v0.18.0 tag in a temp worktree).
