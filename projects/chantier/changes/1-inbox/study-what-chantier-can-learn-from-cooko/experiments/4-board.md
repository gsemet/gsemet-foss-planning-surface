# 4. Server and web client: cookout against chantier 0.21.0

Read in the code on both sides; nothing was run, and the live Board was not touched.
Paths: cookout ones from its root; chantier `board/`, `clients/` = `skills/chantier/scripts/cli/src/chantier/...`.

## Findings in chantier

1. A narrow page (1000px or less) hides every connection state.
   - `clients/web/js/ui/sidebar.js` `heard()` / `heardIcon()` are the only readers of `unreachable(fails)` and `upgraded`.
   - `clients/web/css/shell.css:164` hides `aside.side` at 1000px or less. The phone bar holds the picker, the planning sync dot and the language button only (`index.html`).
   - `clients/web/js/ui/header.js` `notice()` holds only the refused key and newer data.
   - So a phone keeps the last data on screen with no sign when the Board stops or the network drops. The planning sync dot keeps its last colour too.
   - The owner asked to keep both states visible when the sidebar is collapsed (CR-647, web-sidebar-Q8, Q10). The phone was not treated. CR-225 put the line at the sidebar's foot.
   - cookout: `app/modules/routes/lib/workspace-body.tsx` draws `ReconnectingView` above every pane at every width.
2. The web client has no silence check. `clients/tui/link.py:34` drops a socket silent for 15 s (ticks come every 5 s, `board/api/times.py`); `clients/web/js/core/transport.js` waits for the browser's close event and sends nothing on its own. No redial on page visible / network back; the backoff goes to 30 s.
   - cookout's web has no such check either (native EventSource). The source is chantier's own terminal client.
   - Effect on a real phone: not tested.
3. A key changed while the page is away: the upgrade is refused by HTTP 401 before a socket exists (`board/api/ws.py` `_open`); a browser reports 1006, not 4401, so `transport.js` counts a miss and retries for ever; the key field never shows until a reload. A connected page is closed with 4401 within about 2 s (`board/api/push.py` `_close_stale_keys`). Deduced from browser rules, not run.
4. Restart under open pages: the socket closes 1001, the page reconnects, each subscription gives the whole value again (nothing missed). But the page keeps its old JavaScript: `ws-link.js` drops `welcome.server.version`; only another protocol number raises "upgraded", and it has been 1 since 2026-11-20. In that time ops were renamed at protocol 1 (`server.stop` to `board.stop`, 4e1734c6, 2026-12-16; the restart code still asks both). cookout has no such check either.
5. `board --restart` keeps nothing of the address: `board/command.py` takes `settings(projects.home, --host, --port)` and `board/restart.py` uses the old entry only to stop it. Same for the automatic takeover of a seatless server (`forge/watch_seat.py` `taken_over`, `restart.take_over`).
   - Evidence: phone access lost on 2026-12-01 after a restart with no `--host` (recorded as a standing note); CR-707 follow-up "no command prints them after a clean stop"; `site-manager.md:28` asks the agent to remember the last `--host`, `--port`.
   - Today `board.host: network` is in the chantier project's file only; the four other projects of the surface have none, so a start from their session listens on this machine only.
   - The surface root's `chantier.yaml` is a layer read for every project: moving the key there should fix it for this owner with no code (owner's Q10 of CR-426 chose the project's file, for chantier only).
   - cookout: the service keeps its settings; `board update` restarts the same service.
6. Keys: one private key for every browser, every logged-in machine (`clients/profiles.py` stores it) and every watcher. `login.py` `logout` removes the machine's entry and the local profile, not the key's validity. `--new-key` is the only revocation and replaces both keys. A private-key holder can run most chantier commands (`cli.run`), write the backlog and the configuration, start the Griller and stop the Board. The cookie is the key itself, 30 days, plain HTTP.
   - Known and accepted: CR-426 Q2, Q7; CR-449 Q4, Q20, Q22 (holders not told apart); CR-406 section 14 puts "a key per client" out of scope.
   - No lost device or leak to a third party found; only the key in three transcripts (CR-426 Q2), rotated.
   - cookout: a credential per browser, lineage, cascade (ADR 0153, 0145, 0163).

## Where chantier is better
Read key as an allow-list; CSP, nosniff, no-referrer, frame-ancestors none; whole values with `rev`, so no catch-up code; newer-data read-only mode; one server per surface; long-poll binding; no database to back up.

## Refuted
Updater with rollback (no database; build comes from the host's plugin; files are in git). Daily notice (network use; the newer-data banner and watcher lines tell a stale Board). Push notifications on a phone (secure context needed). Secrets at rest (key file is in the git folder, read by the same user). Login link (the cookie would still be one shared key). Client tolerance of unknown values (docs/server-api.md "Versions" has the rule).
