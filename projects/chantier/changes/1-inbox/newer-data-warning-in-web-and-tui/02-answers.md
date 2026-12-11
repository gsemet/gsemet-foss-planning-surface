# Answers

Short name: `newer-data`

- newer-data-Q1 (where the warning shows): a permanent banner at the top of every page of the web UI and at the top of the TUI, until the restart; the rest keeps showing what can be read.
- newer-data-Q2 (actions that write while the board is older than the data): blocked; the board is read-only until the update.
- Not asked, from the user's words: the particular case seen (the `issues` key on the costs page) gets no handling of its own; the message says that data was written by a newer version, update and restart.
- Destination: running batch batch-35.
Spec critic: yes

## Answers after the first specification and its critic (2026-12-11)

- newer-data-Q3 (the build's files change with no version change): nothing. Only a really higher version number counts: no same-version file or data file comparison, no banner, no read-only. The "no notice at equal versions" sentences (AGENTS.md, CONTRIBUTING.md, board-restart.md) stay true.
- newer-data-Q4 (a remote user logged in, board read-only): refuse all of `cli.run`, reads included; the line says to restart the board on the server's machine.

Settled by the Chief of Staff (implementation or the critic's recommendation): the writer and the forge hub keep running while read-only, and `writer.sync` stays allowed; the banner names `chantier serve --restart`; drop the watcher and seat `build` clause (finding 2); a client's declared version counts on both transports (finding 3), and only from a holder of the private key (finding 4); an update of an installed plugin copy is stated as proved for a checkout only, elsewhere relying on the other causes (finding 5).

## Spec critic findings to apply

All of 1 to 5, 7, 8, 10 per the above; 9: also name the banner among the restart triggers of `skills/chantier/references/topics/board-restart.md`. Finding 6 falls with newer-data-Q3.
