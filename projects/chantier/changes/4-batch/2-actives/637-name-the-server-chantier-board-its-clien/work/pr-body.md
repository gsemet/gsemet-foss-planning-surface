## Summary

One process had four names ("the surface server", "the board", "the forge hub", "the writer"), and "board" also meant the web page and Claude Code's pane. This PR gives one vocabulary, in living text and in the code:

- **Chantier Board**: the server (command `chantier board`, was `serve`), with two functions: the **forge reader** (was the forge hub) and the **planning sync** (was the writer).
- **Chantier Web**: the browser page (command `chantier web`, was `webui`).
- **Chantier Live**: the terminal client (`chantier live`, unchanged).
- **Chantier Pane**: Claude Code's read-only pane (`/chantier-pane`, was `/chantier-board`).

The old commands are removed with no alias.

## Deliverables

- Commands: `serve` → `board`, `webui` → `web`; the `board <action>` group is gone; the printed `writer:` line is now `planning sync:`; help topics `writer`/`writer-off` are now `planning-sync`/`planning-sync-off`.
- Code: packages `hub/` → `forge/` and `writer/` → `plansync/`; API op `writer.sync` → planning-sync name, `server.stop` → `board.stop` (a new client sends `server.stop` once when an old Board refuses `board.stop` as unknown); journal `source` values `forge` and `plansync` for new lines (old `hub`/`writer` lines are still read).
- Files in the git folder: `board.json`, `board.json.lock`, `board-forge.lock`, `board-sync.lock`, `board-sync.wake`; old names are read and migrated.
- Older builds: the new Board keeps holding the old `hub.lock` and `writer.lock`, so an older watcher or start never serves the same surface beside it. The line an older watcher ends with is quoted in `help board-restart`: `a chantier board <version> (PID <n>) holds this surface at <host>:<port> and does not answer: stop it (<stop command>), then run serve again`.
- `STATUS.json` `services` keys renamed (old keys still read by Chantier Pane, nothing rewritten on read); Chantier Pane registers `/chantier-pane`, title "Chantier Pane".
- P10 names a user's old `chantier serve|webui|board serve|board webui` allow rules in all three settings files, with their replacements.
- Docs: `docs/web-board.md` → `docs/chantier-web.md`, `docs/boards.md` → `docs/views.md`, `docs/chantier-web/` screenshots retaken, four diagrams placed (`chantier-board.svg` replaces `surface-server.svg`).
- Diagram facts fixed against the code: the forge reader's "runs no git" claim is gone (it reads a listening project's `origin` URL); its issue-comment job is drawn; "six jobs" is now two functions; the Griller runs on Claude Code only; the planning sync runs only with an external surface.

## Blast radius

Grade: 3. A breaking rename of CLI commands, the API, the pane's command and the Board's files in the git folder; rollback means reverting the PR and restarting the Board.

## Autonomous decisions

- New package names `forge/` and `plansync/`; new journal source values `forge` and `plansync`.
- Size budgets raised because the new names are longer: Chief of Staff brief 11,400 → 11,600 (`test_brief_bytes.py`), topics 369,500 → 370,500 and references 700,500 → 701,500 (`test_help_topics.py`).
- Old names kept on purpose: the migration readers, `board/running.py`'s `find_pid`, the `server.stop` fallback sender, journal old `source` values, P10's matcher and `topics/allow-rules.md`, `hooks/register.test.tsx` (asserts the old pane command is not registered), and their tests.

## Known gaps

- The five Chantier Pane screenshots (`docs/board-mod-*.png`) are not retaken: they need a live Claude Code session. **UNVERIFIED:** their title still reads "CR board" in the images.
- **UNVERIFIED:** `/chantier-pane` in a real Claude Code session, and a by-hand run against a real older build's Board and watcher; the faked-older-build tests cover both directions.

<details>
<summary>Details</summary>

## Changes

See Deliverables; the code is `skills/chantier/scripts/cli/src/chantier/` (`declare/`, `forge/`, `plansync/`, `board/`, `status/`), `hooks/register.tsx`, `types/index.d.ts`, the web client, the cards and docs.

## Human decisions

The names, the removal of aliases, the package rename, the file migration and the older-build guard, and the three-file P10 replacement were decided by the user.

## Impacts

Users type `chantier board` and `chantier web`; allow rules naming the old commands must be replaced (P10 offers it); the first `chantier board --restart` after the update stops a Board still on the old build.

## Test plan

- [ ] New or changed tests (they fail on the previous code): migration, guard, `board.stop` and its fallback, old journal sources, `STATUS.json` services, refusals of the old commands, P10 advice, `test_command_names.py`, `hooks/register.test.tsx`
- [x] Local gates at f06566f: `just check-changed`, long gate `scenario`
- [x] Review: approved at 6e4124f (round 5, committed as 6e4124f), move 21955df..f06566f (conflict) approved at f06566f
- [ ] Verified at `<sha7>`

</details>
