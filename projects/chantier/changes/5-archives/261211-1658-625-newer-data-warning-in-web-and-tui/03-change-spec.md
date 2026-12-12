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
loaded modules did not know. A restart fixed it. That case gets no handling of its own (from the
user's words). Note: that key came with commit `232d91e5`, after `v0.17.0`, at the same version
number. Only a really higher version number counts here (newer-data-Q3), so a same-version change
like that one shows no banner; the Chief of Staff has told the user so.

## How a newer version is found

Only a really higher version number counts (newer-data-Q3): no comparison of the build's files at
the same version, no comparison of data files. "Higher" compares versions as versions (`0.17.10`
above `0.17.9`, schema `2` above `1`), never as text. A lower or equal version sets nothing.

The surface server (`chantier serve`, `board/`) holds one finding, **newer data**, for the life of
its process. Once found it stays until the process ends (newer-data-Q1: "until the restart"); it is
never cleared by a later read. It keeps the first cause found, as one short fact (which file or
client, and its version), for the banner's detail. It is found by any of these, checked by the
server itself:

1. **Its own build's version moved on disk.** On the server's tick, no more often than every
   60 s, it reads one file: `chantier/__init__.py` in the build it was started from (the package
   folder of the running process), and compares its `__version__` with the one it loaded. A
   higher version there is newer data. This is proved for a checkout, where the build points at
   the checkout's source (`AGENTS.md`); nothing in the repository proves how a host updates an
   installed plugin copy (in place or in a new folder), so for an installed copy this cause may
   never fire, and the copy relies on causes 2 and 3. The specification states that as a limit;
   the CR does not prove the installed-copy case.
2. **A versioned record above what it knows.** Where the data already carries a version, a value
   above the server's own:
   - a journal line whose `v` is above `hub/journal.py`'s `VERSION` (today `newer()` detects it
     and drops the line as "for no one"; it now also sets the finding);
   - the open batch's `4-batch/batch.json` whose `version` is a higher chantier version than the
     server's `__version__`;
   - a closed batch's record (`batch-NN.json`, `core/batch_records.py`) whose `schema` is above
     that module's `SCHEMA`;
   - a `waits.json` (`core/waits.py`'s `SCHEMA`), the project's `issues.json`
     (`hub/issues_file.py`'s `SCHEMA`) or a CR's `summary.json` (`core/records.py`'s
     `SUMMARY_SCHEMA`) whose `schema` is above the one it reads.

   Each is checked where the server already reads that file; no new read is added for it. No
   version field is added to any file by this CR.
3. **A newer client of the private key.** A chantier client that declares a higher version
   (`chantier-live/<v>`, `chantier-watch/<v>`, `chantier-remote/<v>`), on both transports: the
   `hello`'s `client` on the WebSocket (`board/api/protocol.py`'s `Hello`, `board/api/ws.py`), and
   the request's `User-Agent` over HTTP (`board/api/http.py`; `clients/remote.py` and
   `clients/tui/link.py` already send their `CLIENT` there). Only a client let in with the private
   key counts (`access == "write"`); a declaration made with the public key, or with no key, sets
   nothing (the public key acts on nothing, `AGENTS.md`, remote-cli-Q9). A name that is not
   `chantier-<word>/<version>` sets nothing.

The TUI (`clients/tui/`) adds one check of its own: the server's version, read from the `board`
topic's `version` (as `screen.py`'s header already does, on WebSocket and HTTP alike), above the
TUI's own `__version__` is newer data for the TUI (it reads data from a newer server). It shows the
same banner with "restart `chantier live`" as the remedy. A TUI newer than its server needs no
check of its own: its declared client sets the server's finding (3), which comes back on the
`board` topic.

## Where it shows

### The published API

The `board` topic and `board.get` (`board/overview.py`, `board/reads.py`, `board/api/topics.py`)
carry one new field, `newer`: `null`, or `{ "since": <time>, "running": <the server's version>,
"cause": <the short fact> }`. It changes the topic's `rev` when it appears. It is given to the
public key too (it holds no secret). `docs/server-api.md` documents the field and the refusals
below; `board/api/protocol.json` is kept in step if it lists the board's fields.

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
a refused op: Triage's moves and edits, the inbox's new item, labels and groups, the Configuration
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

## The board is read-only (newer-data-Q2, Q4)

While the finding holds, the server refuses every op of a private-key client that writes or
starts work, in `board/api/ops.py`'s `call`, right after the read-only key's `deny`, HTTP 409 (or
the frame's error) like other refusals:

- **Allowed**: the public key's `READ_OPS`; `history.get`, `griller.get`; `seats.register` (a
  count in memory); `costs.recompute` (memory only, writes no file); `griller.stop` and
  `griller.end` (they stop a run, which only lowers writes); `writer.sync` (it only wakes the
  writer, which keeps running, below); `server.stop` (the way out: `serve --restart` sends it).
- **Refused**, with the line `refused: data written by a newer chantier; this board (<running>)
  is read-only until it is restarted on the newer build (chantier serve --restart)`: every write
  of `write_api.WRITES` (the backlog: new, move, labels, group, ungroup, backlog files, the
  running-batch drop), `config.put`, `griller.send` (it starts a run that writes in a CR's
  folder).
- **Refused, all of `cli.run`** (newer-data-Q4), reads included (`status`, `next`): its child
  runs the server's own, older build. Its line says where the remedy runs, since `serve` cannot
  run through a profile: `refused: data written by a newer chantier; this board (<running>) is
  read-only: restart it on the server's machine (chantier serve --restart there)`.
- An op added later is refused unless it is put in the allowed list (the same default as
  `READ_OPS`).

A Griller run already working when the finding appears is not stopped by the server (the holder
of the private key may stop it); the next `griller.send` is refused.

## What keeps running

- The server's background work (settled by the Chief of Staff): the forge hub keeps reading and
  appending its journal lines, and the writer keeps committing, rebasing and pushing the surface's
  published paths; `writer.sync` stays allowed.
- No file gains a version field; no record is rewritten; the board still records nothing.
- `chantier status` and the watcher's existing "board runs another build / another version"
  lines (`hub/lines.py`, `status/write.py`) stay as they are.

## Documents and cards changed in the same PR

- `AGENTS.md`, the surface server's paragraph: add the read-only state (found from a higher
  version: its causes, the ops it still allows, the two refusal lines) and the read of its own
  build's `__init__.py` at most every 60 s, beside what the server already reads and refuses
  (spec critic finding 10).
- `skills/chantier/references/topics/board-restart.md`: name the banner, and the two refusal
  lines, among the lines on which the restart is offered (its first line) (finding 9).
- The sentences "with no notice at equal versions" in `AGENTS.md`, `CONTRIBUTING.md` and
  `board-restart.md` stay as they are: they remain true (newer-data-Q3).
- `docs/server-api.md` (above) and `clients/web/DESIGN.md` (above).

## Out of scope

- Any handling of the particular case seen (the `issues` key on the Costs page, or an unknown key
  of the configuration in general): no tolerant reading of unknown keys, no special message there
  (from the user's words).
- A build whose files change with no version change (newer-data-Q3): no fingerprint, no banner,
  no read-only.
- A watcher's or seat's record as a cause: `server.json` holds no watcher entry and the seat's
  `build` is a path, not a version (finding 2, dropped); a newer watcher is still found by its
  declared client.
- Proving how a host updates an installed plugin copy (cause 1's limit, above).
- A restart button in the board, or a restart started by the board on its own.
- A newer web client served by an older server (the client's files read live from a newer
  checkout): cause 1 already covers the server's side once the version moves.
- Warnings in other CLI commands, the watcher or `status`.

## Evidence

Tests in `tests/` (in-process, parametrized, few; `just test` stays within its budget):

1. The server's finding from each cause, on a prepared state: a build folder whose
   `__init__.py` holds a higher version; a journal line of a higher `v`; a `batch.json` whose
   `version` is higher; a `batch-NN.json` of a higher `schema`; a `waits.json`, `issues.json` and
   `summary.json` of a higher `schema`; a private-key `hello` of `chantier-live/<higher>`; a
   private-key HTTP call whose `User-Agent` is `chantier-remote/<higher>`. And no finding for an
   equal or lower version; for a build whose files changed at the same version; for a public-key
   `hello` or `User-Agent` of a higher version; for a client name that is not a chantier client.
2. The finding is sticky: once set, a later read with nothing newer leaves `newer` set.
3. `board.get` and the `board` topic carry `newer` (null, then the object), and the `rev` moves
   when it appears.
4. `call` refuses each refused op with its exact line (the `cli.run` line for `cli.run`), and lets
   each allowed op through, `writer.sync` included, while the finding holds; with no finding,
   nothing changes (one parametrized test over the op names, read from `ops.HANDLERS`, so a new
   op is covered).
5. The TUI's model sets its banner from the `board` topic's `newer`, and from a `board` topic
   whose `version` is above its own; the screen's first line carries the words (a test of
   `screen.py`'s drawing, as its existing tests do).
6. The web client: the notice's markup holds the banner when `newer` is set and not otherwise;
   the i18n keys exist in every language file (the existing key test); `DESIGN.md`'s tokens test
   still passes.

Proof at the PR, against the head under test (screenshots per
`.agents/guidelines/screenshots.guidelines.md`): a board started from a throwaway checkout of
the head under test (never the main checkout), then that checkout's `chantier/__init__.py` given
a higher `__version__` by hand: within one tick, the banner on two pages of the web client and in
`chantier live`, a write (a move in Triage) refused with the line, and after `chantier serve
--restart` on the new build, no banner and the write accepted. And the same checkout changed at
the same version (a defaults file key added): no banner, writes accepted.

## Open questions for the Chief of Staff

None. The answers and the Chief of Staff's settlements of 2026-12-11 close the three questions of
the first specification and the critic's findings.
