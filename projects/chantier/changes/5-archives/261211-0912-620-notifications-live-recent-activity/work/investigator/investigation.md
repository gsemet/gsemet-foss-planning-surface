# CR-620 investigation (before round 1)

Paths are under `skills/chantier/scripts/cli/src/chantier/clients/web/` unless said otherwise.
Read at `2b2a9bc7`. Nothing was run in a browser: the browser behaviours below are read from code.

## Entry points

- `js/views/inbox.js` (113 lines): `render` (add the card after `away`), `mount` (add the card's
  stop to `stops`), `after` (today `markShown` only). Drawn on a project and on All projects
  (`views/registry.js`).
- `js/ui/host.js`: mounts once per `project|view`, repaints on every store update; mount waits for
  `ready` (project: `state.data`; All: `state.board`). Leaving runs the cleanup.
- `js/core/transport.js`: `subscribe(topic, args, onEvent(data, rev), onFail)` returns the stop.
- `js/core/refresh.js`: holds `board`, and `project` of the shown project only (`state.data`,
  `data.events`, `data.batch.id`). `router.js` nulls `data` on a project change, so no stale read.
- `js/model/events.js` `eventLine`: `{mark, tone, body}` (markup), words from `t()`.
- Server (unchanged): `board/api/topics.py` `_events` (`rev` = cursor, also when `lines` is empty;
  200 lines per event, the rest follow); `board/state.py` `EVENT_KINDS`, `EVENT_KEYS`, 40 events.
- TUI: `clients/tui/model.py` (`_records`, `record_text`, `Line.holds`, `merged`, `WATCHED`, `FLOW`),
  `link.py` (`after`), `screen.py` `flow` (`several` = more than one project watched, not more than
  one with lines).

## Smallest change

The spec's files: new `js/model/activity.js`, `js/views/activity-feed.js`, `js/views/activity.js`;
edits to `js/views/inbox.js`, `js/core/store.js`, `css/views/inbox.css`, `js/i18n/{en,fr}-inbox.js`,
`DESIGN.md` ("The Inbox page", line 542 sentence); new `tests/test_board_activity_client.py`.
Outside the spec's list: `js/core/paint.js` (risk 4), `scripts/docs_screenshots.py` (evidence),
one sentence in `docs/web-board.md` "Notifications".

- Store raw events and journal entries, word them at draw time (`eventLine` in the view): stored
  words would not follow a language switch. The model returns the extra details as strings.
- Details per kind, to avoid saying twice what `eventLine` already says: `gate`, `verdict`,
  `handback` omit `result`; `round` omits `round`; `order` (not merged/accept) omits `order_kind`
  and `note`; all others get whatever of `result`, `round` (`r<n>`), `order_kind`, `reason`, `note`
  they have. `command` is not a TUI detail. `pr` outside `ship`: show `prNumber` (the TUI shows it).
- Filter on plain text. `body` is escaped markup: matching it would hit tag names and miss `<`, `'`.
- Look: `.block` and `.feed` are styled only under `.home` (`css/views/home.css`). Wrap the card in
  `<div class="home">`, as `views/overview.js` does; `inbox.css` is linked after `home.css`, so it
  only overrides `.t` width (42px is too narrow for `HH:MM:SS`) and the 375px two-line wrap. The
  `.feed` already is a 330px scroll box.
- "Today" for the date prefix: pass `state.now` (server instant) to the pure model.

## Risks

1. **Reopen doubles the record lines.** The spec's store shape (`lines, seen, held, unseen`) has
   nothing for "the last record event shown". Keep, per scope: `lines`, `seen` per project, and the
   last `events` list per project (compare by `JSON.stringify`). "By scope" also needs one such
   object per scope (module `Map`, the shown one written to the store); `seen` is per scope, never
   shared, else All skips lines the project scope already took.
2. **Socket reconnect loses lines.** `transport.js` `attach` resends the original `args`, no `rev`.
   Keep the `args` object and set `args.after` in `onEvent`; both links read it by reference.
   Set `seen` from `rev` as well as from the lines' `seq`: a project with no line yet would
   otherwise resubscribe with no `after` and lose what came while away (the TUI's gap; do not copy
   it). Drop any line with `seq <= seen`.
3. **Scroll hold.** `paint.js` restores `scrollTop` in pixels, so lines added at the top still move
   what is read. Do not draw new lines while scrolled: put them in `held`, merge them on the button
   or on return to the top (and at a new mount). Scroll does not bubble: capture on `root`, as
   `batch-timeline.js` line 222.
4. **Filter caret.** Any change redraws the whole view; `paint.js` restores focus, not the caret
   (expected: caret jumps to 0, typed text reverses; not tried). Smallest fix: save and restore
   `selectionStart/End` in `focusOf`/`restore`, only when `selectionStart` is not null (number
   inputs on Configuration throw on `setSelectionRange`).
5. **Subscription ceiling.** `MAX_SUBS` = 32 per connection (`board/api/times.py`). All projects:
   `board` + 15 x 2 = 31, + the file panel's `griller` = 32. 15 is the most that fits; unsubscribe
   before resubscribing, never hold two sets.
6. **Refusal over HTTP.** One refused sub fails the whole long-poll (`push.py` `_hold`) and
   `http-link.js` never calls `onFail`: "a refused project is dropped" works on the WebSocket only.
   Pre-existing for every topic; the TUI sorts it itself. Rare (a project removed between `board`
   and the subscribe). Leave the transport alone and say so in the PR.
7. **Changing project list.** All projects must resync its subscriptions when `board.projects`
   changes (store listener, diffed), not only at mount. A listener that calls `update()` re-enters
   `draw`: write only when something changed.
8. **A batch that closes with the tab open.** Its record lines stay in memory. To keep D2 ("closed
   batches shows none"), drop a project's record lines when its `batch.id` changes or goes.
9. **Limits.** Each JS file at most 300 lines (`test_server_protocol.py`, Biome), functions 50,
   complexity 10; topic names literal in `subscribe('...')`; no `card`/`card-*` class
   (`test_board_design.py`); `views/inbox.js` must not even mention `localStorage` or
   `core/transport.js` (`test_board_inbox_design.py`). The store's `subscribe` needs an alias.
   On All projects `t()` has no forge, so a GitLab line says "PR" (`eventLine` unchanged by spec).

## Questions for the user

None.

## Evidence plan

Kind: a visible board change with live behaviour. Base = `origin/main`, head = the pushed head.

- Before/after pairs (guideline: `just docs-screenshots-pr <out> <checkout> <views>`, base then
  head, demo, fixed clock), project `shop-api` and All projects, 1400x860 and 375x812.
  The script needs a small change: view `inbox` is a viewport shot, so the card falls below the
  fold (scroll to it or use a taller viewport, as `config` does), and an `inbox-all` step (`p=*`).
- The note line is in the demo already: third newest event, chief-of-staff, CR-145, "the user: the
  express date must not promise Sunday".
- New-lines count (after only): on a served copy of `docs/demo/`, scroll the list down, then write
  from a second tab ("+ New" in a project appends a `board@1` line), screenshot.
- Live, Verifier at the pushed head: a recorded event and a journal line appear with no reload; on
  All projects with their project (write the journal line in a second project); same with
  `?transport=http`; leave and reopen, and restart the server with the page open: no line doubled
  or lost; type in the filter while lines arrive: caret stays.
- Tests: the new test file; `test_board_inbox_design.py`, `test_server_protocol.py`,
  `test_board_design.py` unchanged and green; `just check-changed origin/main` (Biome included).
- Cannot be shown: the self-update in a still image (the Verifier's probe is its proof); the
  "more than 15 projects" line (the demo has 3) and a refused project (by reading only).
