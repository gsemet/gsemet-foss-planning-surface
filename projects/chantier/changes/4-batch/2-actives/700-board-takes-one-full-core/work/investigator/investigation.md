# CR-700 investigation

Smallest change: (1) one store listing method (size/time from `scandir`) used by `fingerprint`, with `work/scratch` pruned and `work/gates` by name only; `counts_for` takes the change kind; `count_files` and `panel.js` skip scratch. (2) Measure, then trim. (3) On asyncio's "Accept failed" report, open a new exclusive socket and `startup` on it (`board/app.py`).

Risks (probed on this machine, Windows 11, Python 3.15.2):
- R1 Folder times in a listing are stale on Windows (5-archives, 6-trash).
- R2 A gate log held open reports `modified` on the folder `work/gates`, not on the log.
- R3 Retrying inside accept never loses the port, so C11 would be moot: reopen instead.
- R4 The idle target has little headroom in the push loop.
- R5 Spin, stop races and refusals other than "port taken" on reopen.
- R6 The panel tree's `work/ · n` heading still counts scratch.

open: none (no question for the user)

## Files and entry points

Under `skills/chantier/scripts/cli/src/chantier/`:

- `board/fingerprint.py`: `counts_for` (25), `_entry`/`_deep`/`_shallow` (46-68), `fingerprint` (71, keep its signature: `context.py:89` and four test files call it).
- `store/folder.py`: add the listing beside `_walk` (215) reusing `_kept` (132); declare it in `store/base.py` `PlanStore` (27). `SurfaceStore` inherits. `tests/test_store_conformance.py` gets it.
  - File: `entry.stat()`. Link entry: `os.stat(entry.path)` (a junction's `entry.stat()` gives the junction), `-` on `OSError`, as today.
  - `DEEP` folders: name only is enough (every entry under them is listed). This also removes the `work/` time moving when `scratch/` appears.
  - `SHALLOW` folders: a fresh `os.stat` per folder entry (R1).
- `board/watch_files.py`: `_watch` (139) drops the kind; `feed` (142-160) passes it to `counts_for`. `test_file_watch.py` calls `feed([str], at)`: keep that form working, or update the calls.
- Rules for both: match consecutive segments `work/scratch` (the folder itself and below: out) and `work/gates` (below it: name only; `modified` on it or below: no walk; added/deleted: walk).
- `board/backlog.py:68` `count_files`: prune `<folder>/work/scratch`. Callers `backlog.py:151`, `crs.py:170`.
- `clients/web/js/panel/panel.js:68`: count `list` without `rel` starting `work/scratch/` (`rel` from `tree.js` `entries`). Read and keep `clients/web/DESIGN.md`; I found no sentence on this figure there.
- `board/app.py` `make_server` (86-113): the `Server` subclass. `board/binding.py:61` `_open` is the exclusive open to reuse.
- Item 2: `board/api/topics.py`, `board/overview.py:69`, `board/reads.py:40,84`, `board/history_page.py:228,241`.
- Docs: `docs/chantier-web.md` "How it sees changes". `CONSTITUTION.md:245-246` ("publishes 1 s after the last change") is the one sentence to judge.

Figure "files", values derived from it: card (`kanban-cards.js:47`, `item-card.js:45`, `targets.js:23,60`), panel head (`head.js:59`), `syncPanel`'s `loaded.count` (`panel.js:84`, set in `load.js:43`), and the state, hence its rev.

## Probes (`work/scratch/probe.py`)

- One accept made to fail with WinError 64: handler told "Accept failed on a socket", listener `fileno -1`, next two clients refused, `is_serving()` True.
- Same with a retry around `loop._proactor.accept`: all clients served.
- Exclusive rebind of the port after closing the listener, one accepted loopback connection still open: succeeded.
- Listing of a parent after a file is added in a subfolder: the subfolder's time did not move; `os.stat` moved.
- File held open: listing size 0, `os.stat` 1000; after close, listing 1000.
- Watch events: new scratch file gives the file and `work/scratch` (modified), no `work`. Gate log growing while held: `modified work/gates` only; on close or append-and-close: `modified work/gates/g.log`; new gate file: `added` the file only. Document held open: events at write, then `modified` on the file at close (so the close opens the second walk). A listing alone: no event.

## Risks

- R1: `_shallow` relies on a folder's time to see what is inside it (`counts_for` counts two levels down). Listing times would lose that on Windows.
- R2: without ignoring `modified` on `work/gates` itself (and folders below), C1's gate-log case still opens a walk each settle and C4 fails. macOS FSEvents may report growth as `added` (not checked): one walk, same print, no rebuild.
- R3: two means. Retry around the private `_proactor.accept` is small but the port is never released, so the spec's "port taken" result (C11) cannot happen. Recommended: `loop.set_exception_handler` (public; pass other contexts to `default_exception_handler`) installed in an overridden `startup`; then, after asyncio has closed the socket, `_open(host, port)` from the captured `getsockname()` and `await self.startup(sockets=[new])`. uvicorn 0.54.0's `startup` replaces `self.servers`, so the normal `shutdown` closes the new listener; `command._run`'s `sock.close()` on the old one is harmless. Accepted connections are untouched. Microsoft's documentation, as I recall it, warns an exclusive rebind may be refused while accepted connections live; my probe succeeded, and C6 must hold one open (it does: the WebSocket).
- R4: the spec's own figure for the `board` topic, 0.01-0.05 s every 2 s, is 0.5-2.5 % of a core before any other thread. Per pass it re-reads `checkout.yml` per project, sorts all projects' events (`history_page.feed`) and hashes the whole payload; `history` rebuilds its answer each pass and `prs` calls `prs.answer` until all done. Also: with a `running` batch and its project watched, the 5-minute cost computation (out of scope) can fall inside a 90 s window and moves the rev (`Live.mark`).
- R5: delay a reopen that follows another within about 1 s; do not reopen once `should_exit` is set, and cancel a pending one at shutdown. A refusal other than "port taken" (address gone) is not specified: retrying a few times then stopping with the reason fits the spec.
- R6: `tree.js`'s folder heading counts what it lists, so it can exceed the head figure. It is the file list, which the spec keeps unchanged.

C5 counts store calls: the walk must not call `stat` per entry. `test_links.py`'s scratch-link test keeps passing with scratch pruned but no longer exercises a link; C5's link must sit outside `work/scratch`.

## Evidence plan

Kind: performance and robustness fix, plus one small visible change (the "N files" figure).

- C1, C2: test surface outside the repository, no remote, own git dir, shape of the spec; Board on `--port 0`, stopped only through its own process handle (never the owner's Board). Before on the main checkout's build, after on the worktree's; read `CONSTITUTION.md` "The package and how it runs" first. Per-thread CPU: `psutil` `Process.threads()` over 90 s; thread names need a harness (in `work/scratch`) that runs the board and dumps `threading.enumerate()` native ids.
- C3: time one `fingerprint` of the large project, before and after, several runs, warm cache.
- C4-C7, C10, C11: tests; C6 must be shown failing on `main`. Inject by patching `asyncio.windows_events.IocpProactor.accept` to fail once after the pending accept; C11 by making the reopen's `_open` raise `EADDRINUSE`. C10's head figure can use the existing node harnesses (`test_web_batch_draw.py` style).
- C8, C9: the named test files, `just check-changed`, the `scenario` long gate.
- Screenshot (project guideline): `just docs-screenshots-pr <out> <checkout> <views>` with the `panel` view (CR-145) and the board view showing its card, base then head. The demo's scripts name no scratch file, so both sides need the same scratch files added to CR-145 or the pair is identical.
- Cannot be shown before merge: the CPU of the owner's real Board; a real client-caused WinError 64 (only the injected one).
