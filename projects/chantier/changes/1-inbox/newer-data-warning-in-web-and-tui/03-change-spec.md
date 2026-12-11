# Warn on data from a newer chantier; the board goes read-only

Short name: `newer-data`. Destination: the running batch, batch-35.

## Goal, in the user's terms

When the web board or `chantier live` (the TUI) runs an older chantier than the one that wrote the
data it reads, say so where it cannot be missed: some data was written by a newer version of
chantier; update and restart. The rest of each page keeps showing what it can read. While the
board is older than the data, it acts on nothing: it is read-only until it is restarted on the
newer build.

What started it: in batch-35, a board left running from before an update showed a raw error on its
Costs page, because the shipped defaults file now held a top-level key (`issues`) that the board's
loaded modules did not know (the key came with commit `232d91e5`, after `v0.17.0`, at the same
version number). A restart fixed it. That case gets no handling of its own (below, "Out of
scope"): the general warning covers it.

## How a newer version is found

The surface server (`chantier serve`, `board/`) holds one finding, **newer data**, for the life of
its process. Once found it stays until the process ends (newer-data-Q1: "until the restart"); it is
never cleared by a later read. It is found by any of these, checked by the server itself:

1. **Its own build moved on disk.** At start the server notes the build it loaded: its
   `__version__` (`chantier/__init__.py`) and a fingerprint of the files of its build that it, or
   the CLI commands of the same build, read live: the `chantier` package's source files at
   `hub/state.py`'s `build_source()`, and the plugin's shipped data the code reads at run time
   (`config/chantier.defaults.yml`, `skills/chantier/roles.yaml`, `skills/chantier/references/`,
   the web client's folder it serves). On the server's tick (no more often than every 60 s; a stat
   walk, no read of contents unless a stat changed), it reads the same files again in the folder
   it was started from (the checkout in the dev mode, the plugin root in the plugin mode): a
   higher `__version__` there, or, at the same version, any of these files changed, is newer data.
   The same-version case is the incident above, and is why a version number alone is not enough.
   It also changes the rule in `AGENTS.md` that says a running process takes later files "from
   the checkout as it then stands, with no notice at equal versions": the notice is now this
   banner (that sentence of `AGENTS.md` is amended in the same PR).
2. **A versioned record above what it knows.** Where the data already carries a version, a value
   above the server's own: a journal line whose `v` is above `hub/journal.py`'s `VERSION` (today
   `newer()` already detects it and silently drops the line as "for no one"; it now also sets the
   finding); a `batch.json` whose `schema` is above `core/batch_records.py`'s `SCHEMA` or whose
   `version` is a higher chantier version than the server's; a `waits.json`
   (`core/waits.py`), `issues.json` (`hub/issues_file.py`) or CR summary (`core/records.py`'s
   `SUMMARY_SCHEMA`) whose `schema` is above the one it reads. No new version field is added to
   any file by this CR.
3. **A newer client or process on the same surface.** A `hello` whose `client` names a chantier
   client of a higher version (`chantier-live/<v>`, `chantier-watch/<v>`, `chantier-remote/<v>`,
   `board/api/protocol.py`'s `Hello`), or an entry of the surface's `chantier/server.json` (a
   watcher's, the seat's `build`) of a higher version than the server's.

"Higher" compares versions as versions (`0.17.10` above `0.17.9`), never as text. A lower or equal
version found in data sets nothing. The finding keeps the first cause found, as one short fact
(which file or client, and its version or "changed at version <v>"), for the banner's detail.

The TUI (`clients/tui/`) adds one check of its own: the `welcome`'s `server.version` above the
TUI's own `__version__` is newer data for the TUI (it reads data from a newer server), shown by the
same banner with "restart `chantier live`" as the remedy. A TUI newer than its server needs no
check of its own: its `hello` sets the server's finding (3), which comes back on the `board` topic.

## Where it shows

### The published API

The `board` topic and `board.get` (`board/overview.py`'s `board_data`, `board/api/topics.py`) carry
one new field, `newer`: `null`, or `{ "since": <time>, "running": <the server's version>,
"cause": <the short fact> }`. It changes the topic's `rev` when it appears. `docs/server-api.md`
documents the field and the refusal below; `board/api/protocol.json` is kept in step if it lists
the board's fields.

### The web client (newer-data-Q1)

A permanent banner at the top of every page, above the view, for as long as `newer` is not null:
in the header's notice area (`js/ui/header.js`'s `notice`, drawn by `js/main.js`'s `drawNotice`),
beside the key notice when both apply. Its words, through i18n keys in every language file
(`js/i18n/en.js`, `fr.js`, ...): "Some data was written by a newer version of chantier. This
board runs <running> and is read-only: update chantier and restart the board (`chantier serve
--restart`)." with the cause as a second, smaller line. It cannot be dismissed. It shows on every
page and every project, All projects included. The views below it draw what they can read, as
today; an error a view already shows (the Costs page's) stays as it is.

While the banner shows, the client's write controls are disabled (the inputs and buttons that call
a write op: Triage's moves and edits, the inbox's new item, labels and groups, the Configuration
page, the Griller's send, a command run), using each control's existing `disabled` look where one
exists (the Configuration page's `writable`). The server's refusal (below) stays the guard; a
control left enabled by mistake shows that refusal's line in the usual toast. The change reads
`clients/web/DESIGN.md` first and adds a "The newer-data notice" section beside "The key notice",
tokens only, no new token unless the section says why.

### The TUI (newer-data-Q1)

A permanent banner line at the top of `chantier live`'s screen (`clients/tui/screen.py`, fed by
`model.py` from the `board` topic, or from the TUI's own check), above the panels, for as long as
the finding holds: the same words as the web, the remedy naming `chantier serve --restart` when it
is the server's finding and "restart `chantier live`" when it is the TUI's own. Its colour is not
the only carrier of the warning (a leading word, "newer data:", says it). `--once` prints the same
line first. The panels below keep showing what they read.

## The board is read-only (newer-data-Q2)

While the finding holds, the server refuses every op of a private-key client that writes or
starts work, with one line: `refused: data written by a newer chantier; this board (<running>) is
read-only until it is restarted on the newer build (chantier serve --restart)`, HTTP 409 (or the
frame's error) like other refusals. In `board/api/ops.py`'s `call`, right after the read-only
key's `deny`:

- **Allowed**: the public key's `READ_OPS`; `history.get`, `griller.get`; `seats.register` (a
  count in memory); `costs.recompute` (memory only, writes no file); `griller.stop` and
  `griller.end` (they stop a run, which only lowers writes); `server.stop` (the way out:
  `serve --restart` sends it).
- **Refused**: every write of `write_api.WRITES` (the backlog: new, move, labels, group, ungroup,
  backlog files, the running-batch drop), `config.put`, `griller.send` (it starts a run that writes
  in a CR's folder), `cli.run` (its child runs the server's own, older build), `writer.sync`.
- An op added later is refused unless it is put in the allowed list (the same default as
  `READ_OPS`).

A Griller run already working when the finding appears is not stopped by the server (the holder
of the private key may stop it); the next `griller.send` is refused.

## What does not change

- The server's background work: the forge hub keeps reading and appending its journal lines, and
  the writer keeps committing and pushing the surface's published paths (Open question 1).
- No file gains a version field; no record is rewritten; the board still records nothing.
- `chantier status` and the watcher's existing "board runs another build / another version"
  lines (`hub/lines.py`, `status/write.py`) stay as they are.

## Out of scope

- Any handling of the particular case seen (the `issues` key on the Costs page, or an unknown key
  of the configuration in general): no tolerant reading of unknown keys, no special message there
  (from the user's words).
- A restart button in the board, or a restart started by the board on its own.
- A newer web client served by an older server (the client's files read live from a newer
  checkout): finding (1) already covers the server's side.
- Warnings in other CLI commands, the watcher or `status`.

## Evidence

Tests in `tests/` (in-process, parametrized, few; `just test` stays within its budget):

1. The server's finding from each cause, on a prepared state: a build folder whose
   `__init__.py` holds a higher version; the same version with a shipped data file changed after
   start (the defaults file gaining a top-level key, the incident's shape); a journal line of a
   higher `v`; a `batch.json` of a higher `schema`; a `hello` of `chantier-live/<higher>`. And no
   finding for an equal or lower version, or for an unchanged build.
2. The finding is sticky: once set, a later read with nothing newer leaves `newer` set.
3. `board.get` and the `board` topic carry `newer` (null, then the object), and the `rev` moves
   when it appears.
4. `call` refuses each refused op with the exact line, and lets each allowed op through, while the
   finding holds; with no finding, nothing changes (one parametrized test over the op names, read
   from `ops.HANDLERS`, so a new op is covered).
5. The TUI's model sets its banner from the `board` topic's `newer`, and from a `welcome` of a
   higher server version; the screen's first line carries the words (a test of `screen.py`'s
   drawing, as its existing tests do).
6. The web client: the notice's markup holds the banner when `newer` is set and not otherwise;
   the i18n keys exist in every language file (the existing key test); `DESIGN.md`'s tokens test
   still passes.

Proof at the PR, against the head under test (screenshots per
`.agents/guidelines/screenshots.guidelines.md`): a board started, then its build's defaults file
given a new top-level key (or the checkout moved on a commit): within one tick, the banner on two
pages of the web client and in `chantier live`, a write (a move in Triage) refused with the line,
and after `chantier serve --restart` on the new build, no banner and the write accepted.

## Open questions for the Chief of Staff

1. While the board is read-only, should its writer (commit, rebase and push of the surface's
   published paths) and the forge hub (its journal lines) keep running? This specification keeps
   them running: neither interprets the data it moves, and stopping the writer would leave the
   newer sessions' files unpublished until the restart. Yes or no?
2. The same-version case (the build's files changed, no version bump, as in the incident) counts as
   newer data here, so in chantier's own dev mode every merge to the main checkout that touches the
   package or its shipped data turns a running board read-only until `serve --restart`. Is that
   wanted, or should the same-version case show the banner without making the board read-only?
3. The banner names `chantier serve --restart` as the remedy, which the Chief of Staff runs on the
   user's yes. Is naming the command in the banner wanted, or only "update and restart the board"?
