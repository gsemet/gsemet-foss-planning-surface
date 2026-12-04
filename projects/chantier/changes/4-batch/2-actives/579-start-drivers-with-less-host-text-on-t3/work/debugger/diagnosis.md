# Diagnosis: the two surface-board failures of the local long gate at 716d79d

Verdict: neither failure comes from this stack. Both are timing flakes in code and test helpers
that are byte-identical on main, and the first has failed the same way, with the same detail, at
a main commit. Nothing here calls for a fix in CR-579 or the stack below it. Run the gate again.

## What the stack touches

`git diff --stat main...HEAD` (716d79d) touches nothing under `chantier/hub/`, `chantier/writer/`,
`chantier/procs.py` or `chantier/core/files.py`. Under `chantier/board/` it touches only
`griller_host.py` (an `--effort` flag on the board Griller's `claude -p` argv, which neither check
runs). In `scenario/run_scenario.py` it changes one check in `remote_board`, not `hub_watch`
(failure 1) or `one_board` (failure 2), and not the helpers they use (`surface_entry`,
`surface_pid`, `until`, `watcher`). The rest of the CLI diff (brief, help, effort, leases, phases,
a `BatchRecord.effort` field) is not on the watcher's or the server's path to these lines.

## Failure 1: "another session's `seat take` ends A's watcher with the seat line"

Seen (scenario/results/20261204-064629-15164/surface-board-github.md:812):
`['watch: forge check not made: the server at 127.0.0.1:61899 did not answer: <urlopen error [WinError 10061] ...>', "watch: the seat of demo is another session's now; ended"]`.
The check wants the seat line alone (run_scenario.py:2860-2864).

Proof it is not this stack's: the same check failed with the same two lines (a refused connection
followed by the seat line) at 4e5c55ff, a main commit below the stack's base. See
`4-batch/3-done/570-.../work/gates/scenario.log` (first line 4e5c55ff..., surface-board 394/395)
and `scenario-report-1.md` (port 64529). It also failed in earlier local gates of CR-401 and CR-456
(batch-29) and CR-561 (batch-33, 2026-12-02, before this stack), and once in CI on PR 573
(run 47238733412, attempt 1, ubuntu). Copied to `evidence/debugger-surface-board-flakes.md`.

Cause: a race between two 10 s clocks that run out of phase.
- The board started with `--seat` checks its seats every `SEAT_CHECK_S` = 10 s and at each
  request (`board/seats.py:12`, `_loop` at :51). Once `seat take sess-z --over sess-a` lands, it
  stops on its next check.
- The watcher checks the seat only every `SEAT_CHECK_S` too (`hub/watch.py:315-322`), but on
  every 1 s poll `_wake` can call the net (`watch.py:337`, `hub/watch_net.py:65-82`). Under the
  test times `1:4`, `wake_every` and the net's spacing are about 4 s, and with A's batch paused and
  no open PR the hub's read of the project is absent, so `Net.due` is true.
- When the board stops before the watcher's next seat check, a net ask in that gap gets
  `WinError 10061` (ECONNREFUSED on Linux) and holds a `FORGE_NOT_MADE` line. `lines(SEAT)`
  (`watch.py:363-367`) prints `net.take()` before the seat line, so two lines come out.
Whether it shows depends on where the two clocks happen to stand, which is why it fails once in
several runs on Windows and Linux alike.

Where to fix it (not done here):
- Product: in `Watch.lines`, drop the net's held failure when the reason is `SEAT` (a seat that
  moved makes a refused server expected), or check the seat before `_wake` calls the net once the
  link is lost (`watch.py:315-339`).
- Or test-only: in `hub_watch`, accept `FORGE_NOT_MADE` lines before the seat line.
The product fix is the better one: the user is told noise as the watcher ends.

## Failure 2: "one process serves the surface: ... no second `serve` of this surface runs"

Seen (scenario/results/20261204-070646-34476/surface-board-github.md:1121): `None [18532]`.
Read: `surface_pid(sw)` was `None`, and `servers()` found one serving process. The checks that
follow in the same unit passed: the hub entry names a PID, a merge is told once, and the restart
works. So the server entry was there before and after; only that one read missed it.

Cause: the scenario's `surface_entry` (run_scenario.py:2504-2509) reads `server.json` with a
plain `Path.read_text` and reads any `OSError` as `{}`. On Windows, opening a file while another
process `os.replace`s it raises `PermissionError`, as chantier itself says in
`core/files.py:97-107` (`retry`); chantier's own readers (`hub.state.read` through
`core.files.read_text`) retry for up to 1 s, but the scenario helper does not. At that moment
the watcher has just linked, so the hub writes its entry (`idle` false) and the writer writes
its entry: `server.json` is being rewritten often, exactly as the check reads it.

Reproduction (no scenario, about 25 s):
`uv run --no-sync --project <checkout> python work/debugger/probe_server_json_read.py <scratch dir>`.
One child process rewrites `server.json` through `hub.state.modify`; the parent reads it both
ways. Output on this machine (`probe_server_json_read.out`): the scenario's read missed the
`server` PID 499 times in 42,623 (359 `PermissionError`s), and `hub.state.read` missed it 0 times.
The probe uses only `hub/state.py` and `core/files.py`, which are identical on main, so the result
holds without the stack. No earlier local gate log of this check failing was found. It is rare
because the single read has to fall inside a replace.

Where to fix it (not done here): `surface_entry` in `scenario/run_scenario.py:2504` should read
through `chantier.core.files.read_text` (the retry), or call `hub.state.read`. Or the check at
:3308-3313 should wait with `until(lambda: surface_pid(sw) is not None)`.

## Not done

I did not run the whole long gate or the surface-board unit, as the brief asked: the main-commit
failure and the probe are the proof. I did not run `just check`, and I claim no check here.
