# Bring an idle Board near zero CPU and keep it listening

## Goal

The Chantier Board takes about one full core all day on the owner's Windows machine, even when
nobody uses it. After this CR an idle Board takes nearly no CPU.

On Windows, one failed connection can also leave the Board alive but deaf: every watcher then says
it "does not answer", and only `taskkill` clears it. After this CR the Board keeps listening.

## What was found

Paths below are under `skills/chantier/scripts/cli/src/chantier/`. Measured on 2026-12-27, Windows
11, chantier 0.20.0, read-only, on the owner's live Board (6 projects, 8 connections, batches
running in two other projects).

### The CPU: walking the planning files

- The Board took 0.81 core over 90 s. Two threads held 98 % of it: one 58 s, the other 12.5 s.
- The first is the file watch (`board/watch_files.py`), identified by its start time, its mostly
  kernel time and by ruling out the others. A bare notification loop on the same folder took 2.9 s
  of CPU in 200 s, start included, so waiting for notifications is not the cost.
- After each settled change, `Context.settle` calls `fingerprint` (`board/fingerprint.py`), which
  walks the whole project. For every entry, `_entry` calls `store.stat`, which runs one `lstat` per
  component of the path, then a `stat` (`store/folder.py`, `_r` and `stat`).

| Project | Entries under `4-batch` | One walk today |
|---|---|---|
| `markdown-okf-schema-studio` | 25,394 | 14.8 s (12.7 s of CPU) |
| `chantier` | 4,667 | 2.8 s (2.2 s of CPU) |
| `okf-schema` | 644 | 0.18 s |

- About 22,000 of the 25,394 entries are in the CRs' `work/scratch/`: agents' throwaway files, never
  published. Writing one opens a new walk, because `counts_for` counts everything under `4-batch`.
  So does each write to the log of a running gate (`work/gates/*.log`).
- With one file changed every 10 to 30 s in the large project, the walks nearly follow one another.
  This is why a restart changes nothing. The load does fall when changes are rare: 0.35 core over a
  later, quieter 200 s.
- For comparison, a plain `os.scandir` pass that takes size and time from the directory entries read
  the same 25,396 entries in 0.4 to 0.5 s, and 0.06 s without `work/scratch/`.

The second thread is the push loop (`board/api/push.py`). When the fingerprint moves it rebuilds the
project's state (`project_state`, `board/state.py`): 2.3 s for the large project, 1.2 s for
`chantier`. A scratch file or a growing gate log triggers it too. With nothing moved, its reading of
the `board` topic takes 0.01 to 0.05 s every 2 s; the other topics were not measured.

The slow answers to the watcher and the red long gate of CR-696 fit this load, but the link is not
proven.

### The deaf Board: asyncio closes the listener

On Windows, uvicorn runs asyncio's `ProactorEventLoop`. When one accept fails with an `OSError`, its
accept loop reports "Accept failed on a socket", closes the listening socket and does not start
again. `WinError 64` means that the client left before its connection was accepted.

Reproduced on a loopback test server by making one accept fail with `WinError 64`: the next client
was refused, the connection already open stayed open, and `server.is_serving()` still said true. That
flag therefore cannot be used to detect the fault.

## What changes

### 1. A cheap look at the planning files

In `board/fingerprint.py`, and in the store it reads through (`store/base.py`, `store/folder.py`):

- A walk takes each entry's size and time from the folder listing instead of checking the whole path
  again for every entry. The read still goes through the store, and a link that leaves the planning
  folder is still neither listed nor entered.
- On Windows the listing can give an old size and time for a file that a program still holds open
  (checked on 2026-12-28: 0 bytes listed for 1,000 written, and the right size once the file was
  closed). A file written and then closed must still show in the usual time.
- `work/scratch/` of a CR is not walked, and a change in it opens no walk (`counts_for`). The
  folder's own entry is left out too, because its time moves when a file is added in it.
- The growth of any file under `work/gates/`, a gate log or a worker's output file, opens no walk
  and rebuilds no state. A file that appears or goes still counts, because the "N files" figure moves with it. Today `counts_for` gets
  the path only, and `FileWatchThread.feed` (`board/watch_files.py`) drops the kind of change.
- `counts_for` and `fingerprint` keep agreeing: what one leaves out, the other does too.

Everything else that moves the fingerprint today still does, a `.lease-hold.*.run` file included.
The settle times stay: a change shows about 1 s after the last write, and at most 5 s into writes
that never pause. The 5 s check mode uses the same cheaper walk.

A CR's "N files" figure leaves out its scratch files, in both places that show it:

- On the cards: `count_files` (`board/backlog.py`), which `board/crs.py` uses too.
- In the panel's head: `panelMarkup` (`clients/web/js/panel/panel.js`) takes the length of the file
  list today. Left as it is, the card and the panel would give two figures for one CR. The web
  client's `DESIGN.md` is read first and kept true.

The panel's file list still shows the scratch files. An open panel reads its list again when the
figure moves (`syncPanel`), so a new scratch file alone no longer refreshes it: the file shows at the
next opening, or when the figure next moves.

### 2. No state rebuilt for nothing

The push loop rebuilds a project's state only when something the Board shows may have moved. The
first change gives most of this. The Coder measures again after it, and reduces what is left, in the
reading of any watched topic (`board/api/topics.py`), only as far as the idle target needs.

**Idle** means that nothing the Board shows changes, even while agents write scratch files or a gate
runs. **The idle target** is at most 3 % of one core over 90 s.

### 3. The Board keeps listening after a failed accept

In `board/app.py` (`make_server`) or beside it. The Coder chooses the means. The result:

- After a failed accept, the Board accepts new connections at the same address and port, with no
  action from the user.
- The connections already open stay open, and their subscriptions go on.
- One line on stderr says that an accept failed and that the Board still listens. Repeated failures
  neither end the listening nor make the Board spin.
- If the Board cannot listen again because another program took the port, it says so on stderr and
  stops cleanly.
- A normal stop is unchanged: it closes the listener, and nothing opens it again.
- The exclusive bind on Windows (`board/binding.py`) is kept: no other program can share the port.

### 4. Docs

`docs/chantier-web.md`, "How it sees changes": say which files of a CR the Board does not follow.
`CONSTITUTION.md`, "The Chantier Board", is changed only if a sentence there is no longer true.

## Decisions kept

- core-restatement (2026-12-27, accepted by the owner): find the cause of the CPU load and bring an
  idle Board near zero; the Board keeps listening after a failed accept (the Windows `WinError 64`).
- core-choices (2026-12-28, accepted by the owner): idle means nothing the Board shows changes,
  scratch writes and a running gate included, at most 3 % of one core over 90 s; a CR's "N files"
  figure leaves out scratch files, which the file list still shows; if the Board cannot listen again
  (port taken), it says so on stderr and stops cleanly.

## Out of scope

- Deleting or archiving the content of `work/scratch/`.
- The watchers' own CPU, the 5-minute live cost computation, the forge reader and the planning sync.
- The 2 s push period, the settle times, the API and the look of the web client.
- Restarting the Board by itself, or any new configuration key.
- The file count of the backlog's index (`status/views.py`), which is not the Board's figure.

## Evidence

The measures use a planning surface made for the test, outside the repository and with no remote. A
copy of the owner's surface would let its planning sync push. It holds one project with at least
25,000 files under `4-batch`, most of them in `work/scratch/`, and five small projects, the shape of
the owner's surface. The owner's Board is never stopped or replaced for a measure.

- **C1**: the CPU of the Board's process before (`main`) and after (this branch), on Windows, on that
  surface, over 90 s once started, with 8 connections open (watchers and open web pages, the topics
  watched named in the report) and a `--seat`, in three cases: no file changes; one scratch file written every 5 s; one gate log growing every second. The report gives
  the figures per thread. After: at most 3 % of one core in each case.
- **C2**: the same surface with a real change every 10 s (a CR's `STATUS.json` rewritten): before and
  after figures, reported, with no target.
- **C3**: the time of one `fingerprint` of the large project, before and after, on Windows. After: at
  most 0.5 s on the owner's machine.
- **C4**: a test shows that a change under `work/scratch/` and a growing file under `work/gates/`
  open no walk and leave the fingerprint as it was, and that a CR's document, `batch.json`,
  `events.jsonl` and a `.lease-hold.*.run` file still move it, as does a gate file that appears or
  goes. On Windows, with notifications, a file held open, written, then closed moves the fingerprint
  within the usual settle time. It counts calls
  and holds no time limit.
- **C5**: a test shows that the walk makes no per-entry path check, by counting the store's calls,
  and that a link leaving the planning folder is still left out.
- **C6**: a test on the real server (`make_server`) makes one accept fail with `WinError 64`. A new
  client is then served on the same port, a WebSocket opened before still gets its events, and the
  stderr line is there. It fails on `main`. It runs on Windows and is skipped elsewhere.
- **C7**: the same with several failures in a row, then a normal stop: the Board ends within its usual
  bound and the port is free.
- **C8**: `test_file_watch.py`, `test_board_stop.py`, `test_server_api_ws.py` and
  `test_store_conformance.py`, in `skills/chantier/scripts/cli/tests/`, still pass, with the settle
  times unchanged.
- **C9**: the long gate `scenario`, as the project's rules ask for a change to the CLI.
- **C10**: a test shows that a CR's "N files" figure leaves out its `work/scratch/` files, the same on
  its card and in the panel's head, and that the panel's file list still shows them.
- **C11**: a test makes an accept fail while the port cannot be taken again: the Board says so on
  stderr and stops cleanly, within its usual bound. It runs on Windows and is skipped elsewhere.

| Host | CPU and file count | Failed accept |
|---|---|---|
| Windows, file notifications | C1 to C5, C10 | C6, C7, C11 |
| Linux, file notifications | C4, C5, C10 in CI | not concerned: asyncio's loop there keeps its listener |
| macOS, file notifications | C4, C5, C10 in the macOS workflow, after the merge | as Linux |
| Any system, 5 s check mode | C4 and the check mode test of `test_file_watch.py` | as its system |

After the merge, on the owner's yes to a restart, the CPU of the real Board over 90 s is compared with
the 0.81 core above. This is a follow-up, not a condition of the PR.

## Questions for the Chief of Staff

None open: the three questions were answered by core-choices (2026-12-28).
