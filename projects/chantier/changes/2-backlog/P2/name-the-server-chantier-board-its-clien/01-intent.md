# Intent

Today "board" means two things: the web page and the server process (`chantier serve`, restarted with
`serve --restart`). "webUI" and "TUI" name the clients, and the docs say "surface server", "forge hub"
and "writer" for the same process. The user wants one clear vocabulary.

## The names (the user's decision)

- **Chantier Board**: the server. It holds the state of everyone (record, planning folder, journal,
  forge hub, writer). It is what is started, restarted and replaced.
- **Chantier Web**: the page in the browser (`chantier webui` today). A client of the Board.
- **Chantier Live**: the terminal client (`chantier live`). A client of the Board.

"Chantier Board" suffices as the name; no other name for the server (Grue, Blackboard, etc. were
discussed and set aside).

## Scope

Wording only: docs, cards, CLI messages and texts, the web client's title. No command is renamed
unless the user says so later (`chantier serve`, `webui`, `live` stay).
