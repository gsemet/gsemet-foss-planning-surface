# Spec critic findings (2026-12-10)

1. **inconsistency** — spec area 2, "The flag" against "The Griller's watcher at a take-over" and Evidence 1(b) against 3; `hub/watch.py:286-297` and `:202-203`. Touches behaviour.
   - The flag "skips the seat rule", and test 1(b) wants a spawn with "a seat naming another session". The take-over point and test 3 want "starts no server while the seat names a session".
   - The watcher cannot tell a dead seat from the Chief of Staff's. Today a lost link retried after 5 s with no server recorded goes straight to `start_board()`.
   - In the take-over gap (old server stopped, new one not yet recorded) the seatless watcher would spawn and race the Chief of Staff's start.
   - The same hole opens at a restart "with no new question" after its end: with the seat held by a live Chief of Staff and no server, it starts one beside that Chief of Staff, against offline-Q9.
   
   Draft question: "With no server running and a seat that names a session, what does the seatless watcher do?"
   1. (Recommended) It starts a server only at the start the user's yes covered. After it has seen a take-over, or at any restart, it starts none while the seat names a session: it ends with its line, and the Griller applies CR 610's isolation test again before starting it again.
   2. It always starts one, whatever the seat; the Chief of Staff's watcher takes it over again.
   3. It never starts one while the seat names any session, so an isolated Griller with a stale seat gets no server until the user frees the seat.

2. **intent** — spec area 2, "Take-over" ("a watcher that holds the seat") and Out of scope; `topics/board.md` line 4; `board/command.py:313`; `board/options.py:16`. Touches behaviour.
   - The owner said: « Quand un CoS est lancé sur cette machine, il prend le serveur ». The spec has only a seat holder's watcher take over.
   - A Chief of Staff on a host that cannot run the watcher starts `serve --seat <id> --forge-always`, which today registers on the running board.
   - It would stay on the Griller's server, which follows no seat, has no `--forge-always`, and stops 30 minutes after its last client. `options.py` refuses exactly that pairing for a board the pull path relies on.
   
   Draft question: "A Chief of Staff that starts the board alone (no watcher on its host) finds a server a Griller started: what happens?"
   1. (Recommended) Its `serve --seat` takes it over too, as its watcher would.
   2. It joins it, and its line names `serve --restart` as the way to take it, on the user's yes.
   3. Out of scope, written as such, with the idle stop named as a known limit.

3. **inconsistency** — spec Words ("writer `not running` or `stopped`"), area 1 "Start", area 2 "The command" and "What it tells"; `writer/loop.py:100-113`, `writer/lines.py:150-165`, `writer/record.py:20`. Touches behaviour.
   - In `stopped`, a server runs with a dead writer; the same holds for an older board serving with no writer. The seatless watcher "links and starts nothing", so the offer's promise ("so that what it records is published") and the `watch (no seat)` line are false there.
   - "The writer `stopped`" is also listed as a waking line, but `fail()` writes only `server.json`. No journal line exists for it, and the watcher reads only the `events` topic.
   
   Draft question: "The seat shows the writer `stopped` (a server runs, its writer died): what does an isolated Griller do?"
   1. (Recommended) No offer and no `watch (no seat)` line: CR 610's local path, saying in one line that a Chief of Staff restarts the board. A `stopped` that comes later reaches the Griller through `seat`'s `writer:` line at its next write, not through the watcher.
   2. The same, plus a new journal line for `stopped` that the seatless watcher tells (the writer and the schemas join the files).
   3. Offer anyway; the seatless watcher replaces that server (a second take-over rule).

4. **inconsistency** — spec area 2, "What it tells", and Evidence 3; `hub/schemas.py:321` (`sync-resumed@1` has `wakes` False), `hub/journal.py:388`. Touches behaviour.
   - The spec has the seatless watcher wake for `sync-resumed@1`. Today that type wakes no watcher and is told with the next block.
   
   Draft question: "Does the end of a publication problem wake the Griller?"
   1. (Recommended) No: told with the next block, as for the Chief of Staff today.
   2. Yes, for the seatless watcher only.

5. **inconsistency** — spec areas 4 and 5 list no docs. Not behaviour.
   - The hub's start rule is restated in `CONTRIBUTING.md:145-150` and `:162`, and in `docs/web-board.md:243-247`.
   - `docs/proofs/claude-code.md`, `copilot.md` and `t3code.md` each have a `run-watcher` section.
   - `AGENTS.md` says of `server.stop`: "`chantier serve --restart` sends it … on the user's yes each time".
   
   Fix: add these files to area 4 or 5 — the seatless watcher as a starter, the take-over as a second sender of the clean stop under the one watcher-and-board yes, and a Griller line in each host's proof (unproved).

6. **inconsistency** — spec area 3 against area 2; `hosts/copilot.json` `run-watcher` ("the Chief of Staff also runs the printed `watch --once` command at each user message"), and the T3 Code background-command way (same sentence). Not behaviour.
   - The spec refuses `--no-seat` with `--once` and prints no pull command for the Griller.
   
   Fix: the row's added sentence says the Griller has no pull path — where the end wakes no turn, one line and CR 610's local path.

7. **inconsistency** — spec "Questions for the Chief of Staff" 1 against the CR folder. Not behaviour.
   - `depends.json` already holds `{"after": ["offline-griller-and-on-demand-surface-sync"]}`. CR 610's folder is `610-offline-griller-and-on-demand-surface-sy`, a cut name; I did not check that the entry resolves.
   
   Fix: drop the question or reword it to what is still open, and check the entry resolves.
