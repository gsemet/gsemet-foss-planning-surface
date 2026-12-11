# CR-625 investigation: warn on data from a newer chantier; the board goes read-only

Base: branch `chantier/batch-35/cr-625-...` on `origin/main`, tree clean, nothing run, nothing changed.
Paths below are under `skills/chantier/scripts/cli/src/chantier/` unless said.

## Smallest change

### Server: the finding

- New leaf module `core/newer.py`: a process-wide, sticky, first-cause finding (`note(cause)`,
  `found()`, `reset()`), and one version compare (int tuples; unparsable sets nothing;
  `pyproject.toml` has no `packaging`). Process-wide because most versioned readers sit in `core/`
  and `hub/` with no `Context`. CLI processes set it too, harmlessly.
- Hooks, each where the server already reads:
  - journal `v`: `hub/journal.py` (`newer()`, called from `_effective`/`read`);
  - open batch `version`: `core/records.py` `read_batch_json`, on the raw dict before validation
    (the one reader for `board/state.py`, `costs.py`, `history_page.py`, `config_api.py`,
    `hub/batch_prs.py`);
  - closed records `schema`: `board/state.py` `_history()`. The server parses `batch-NN.json`
    there itself; hooking only `core/batch_records.read_record` would never fire in the server;
  - `waits.json`: `core/waits.py` `read_file`, before `problem()` turns it into `WaitsInvalid`;
  - `issues.json`: `hub/issues_file.py` `read`, before `_valid` calls it unreadable;
  - `summary.json`: `summaries/store.py` `read`, peeking at the raw `schema`, also when
    validation fails;
  - HTTP `User-Agent`: `board/api/http.py` `serve`, when `found.access == "write"`;
  - WS `hello.client`: `board/api/ws.py` `_hello`, after the refusal check, when access is `write`;
  - own build: `board/command.py` `_run`, composed into `PushThread`'s `on_pass` (runs every pass,
    observed or not). Parse `__version__` from the package's `__init__.py` (do not import it), at
    most every 60 s; take the path and the monotonic time as arguments for tests.

### Server: publication and refusal

- `board/overview.py` `board_data`: set `data["newer"]` as the LAST step, so reads made by the same
  call count. `reads.for_read_key` only swaps `local_url`, so the public key gets the field.
- `board/api/topics.py` `_board`: add `data["newer"]` to the hashed values. The push loop re-reads
  the topic each pass, so no wake is needed.
- `board/api/ops.py` `call`, right after `deny`: refuse (409) any name outside
  `READ_OPS | {history.get, griller.get, seats.register, costs.recompute, griller.stop,
  griller.end, writer.sync, server.stop}`; `cli.run` gets its own line. Every write route goes
  through `call`. `write_api.WRITES` includes `journal.rescan`, so rescan is refused too.
  `protocol.json` lists frames and arguments only: unchanged.

### Web (`clients/web/`)

- **`js/core/refresh.js` `lines()` must include `newer`.** It stores a `board` event only when
  `projects` or `writer` differ, so without this the banner never appears on an open page.
- `js/ui/header.js` `notice`: the banner block beside the key notice, cause on a second line.
  New keys in `js/i18n/en*.js` and `fr*.js` (`notice.*` lives in `en.js` / `en-board.js`).
- Controls to disable while `state.board.newer`:
  - `js/main.js` `drawFrame`: `#new`;
  - Triage: `triage/postit.js` `draggable`, `triage/selection.js` bar (moves, group, label),
    `triage/columns.js` ungroup and "ready", `journal/journal.js` rescan;
  - `edit/markdown-editor.js`: Edit button, and Save of an editor already open;
  - `views/config.js` `render`: pass `writable: false` (host.show re-renders on every store
    change); do not show the unrelated `config.read_only` note; disable a pending Save bar;
  - `panel/griller.js` `fill`: Send (the Grill button is shipped off, `GRILL_BUTTON = false`).
  - Left enabled: writer sync, cost recompute, journal open, Griller stop and end.
- CSS (`css/shell.css`): the cause line on its own row. DESIGN.md: "The newer-data notice".

### TUI (`clients/tui/`)

- `model.py`: a banner from `board["newer"]` (remedy `chantier serve --restart`), else
  `board["version"]` higher than `__version__` (remedy: restart `chantier live`). One per board,
  with its label when several.
- Keep the compare local: `tests/test_live_link.py` `ALLOWED` lets the TUI import only itself,
  `core.errors` and `__version__`.
- `screen.py`: wrap the banner to the width and give it its own `Layout` row above the header.

### Documents

`AGENTS.md` (surface server paragraph), `skills/chantier/references/topics/board-restart.md`
(first line), `docs/server-api.md` (field on `board.get`, the two refusals), `clients/web/DESIGN.md`.

## Risks

- **Values derived from the TUI's header height.** A banner row takes lines from the body:
  `header_height`, `body_height`, `body_rows`, `_plan`, the `render` split, the mouse `body` range
  in `_event`, and `commands/live.py` `height_for` (which `--once` uses and which takes no width
  today). Passing `height - banner` into `_plan`, offsetting the mouse range and adding the rows in
  `height_for` covers them all.
- The header `Text` is `no_wrap` with ellipsis and `--once` is 120 wide by default: the banner
  (about 200 characters) put inside it would lose the remedy. It must wrap.
- **No generic disabled look in the web.** Only `.costs .btn`, `.abtn`, the batch view and
  batch-nav buttons have a `:disabled` style; `.btn` and `.btn.pri` set their own colours, so a
  bare `disabled` looks enabled. The spec asks for the existing look "where one exists"; a small
  `.btn:disabled` rule (as `.costs`) would also grey today's disabled "ready" and rescan buttons.
- Global sticky state leaks between in-process tests: reset it in an autouse fixture in
  `tests/conftest.py`, or later write tests get 409.
- The check precedes the handler: a direct API write that is itself the first read of a newer
  `summary.json` passes once and could rewrite it. A board with a client watching has read the
  summaries already.
- Journal and `issues.json` causes fire only when something reads them (a watched board, the
  observed hub).
- By design, one newer client (a plugin copy's watcher, `chantier live`, a logged-in CLI) makes the
  board read-only for everyone until restart, and that client's own `cli.run` is refused at once.
- An unknown op answers 409, not 404, while read-only (follows "right after `deny`").
- The batch views fill the window with flex, no fixed offsets: the banner takes height from them
  and breaks no computed value; check a short window once.

## Questions only the user can answer

None.

## Evidence plan

Kind: behaviour change in the server API, the web client and the TUI. `AGENTS.md` and
`.agents/guidelines/screenshots.guidelines.md` rank above this plan.

Tests (few, parametrized, in-process): each cause and each non-cause (equal, lower, same version,
public key, non-chantier name); stickiness; `newer` on `board.get` and the topic `rev`; `call` over
`ops.HANDLERS` with the two exact lines; TUI model and screen (banner first, remedy not cut at 120);
web notice markup and the i18n keys in both languages; the DESIGN tokens test.

Proof against the PR's head, on a throwaway clone of it (never the main checkout) serving a copy of
`docs/demo/` made a git repository (as `docs_screenshots.py` `make_surface`/`start_board`, `HOME`
redirected, `--port 0`):

| What | Before | After | Shown by |
| --- | --- | --- | --- |
| Banner, two web pages | base: no banner | head, `__version__` raised by hand: banner within 60 s | screenshots (Playwright, the script's `fix_board` paths) |
| Controls disabled | base | head: Triage, Configuration | screenshots |
| TUI banner | base: `live --once` | head: banner first | `--once` output, image per the guideline |
| Write refused | head before the raise: `backlog.move` 200 | 409 with the exact line | command output of the HTTP call (the UI control is disabled) |
| After restart on the new build | banner, 409 | no banner, 200 | command output, one capture |
| Same version, defaults key added | - | no `newer`, no 409 | command output |

- Run `serve --restart` only from the throwaway surface: from anywhere else it can stop the
  user's live board.
- If the added defaults key itself makes a read fail, that is the out-of-scope original case; the
  check is only "no banner, no newer refusal".
- No image may show the username or home folder: the TUI header prints the served path in full, so
  put the demo copy on a neutral path or crop it.
- Cannot be shown: cause 1 on an installed plugin copy that a host updates (the spec states the
  limit); a real newer release writing data (versions and schemas are raised by hand).
