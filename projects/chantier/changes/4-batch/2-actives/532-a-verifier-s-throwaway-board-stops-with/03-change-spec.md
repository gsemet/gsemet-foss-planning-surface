# A Verifier stops its throwaway board before it ends

## Goal

A throwaway board that a Verifier starts to prove a claim (`chantier serve --port 0` over a scratch
project) stops when the Verifier ends and never outlives it. In batch-30 one did outlive it, held
the CR's folder, and `order merged CR-460` failed with WinError 5 until the user agreed to stop the
process by hand. After this change the Verifier's own card says how it stops that board with the
board's own clean stop, and what it does when that stop does not happen.

## Today

Read at `5776b305` (main). Paths are relative to the repository root.

- `skills/chantier/references/topics/verifier-scratch.md` (`$CHANTIER help verifier-scratch`, named
  by `verifier.md`'s "Rare cases" for "a scratch project to make") is where a Verifier reads how to
  make a throwaway. Its first paragraph ends "You remove it at your end." It says nothing of a
  process the throwaway started. A board started over the scratch project keeps its file watch and
  its handles on the scratch folder, which sits under the CR's folder
  (`<CR folder>/work/scratch`); the folder cannot be moved or removed while it runs, which is
  what failed `order merged`.
- The board has the means already, so no code changes:
  - `server.stop` (`board/api/ops.py`, `_server_stop`; `docs/server-api.md`): a private-key op that
    stops the board by Ctrl-C's path (the writer's last cycle runs, then the `server` entry of
    `chantier/server.json` in the git folder goes), answering `{stopping, pid}`; refused with HTTP
    409 while a client's `cli.run` command runs. Over HTTP:
    `POST /api/v1/call/server.stop` with the header `X-Chantier-Board-Key: <key>`.
  - `--stop-idle` (`declare/serve.py`, `board/idle.py`): the board stops by itself after 30 minutes
    with no client.
  - `serve` prints the picked port and the link with its key when started with `--port 0`; the
    key is also in the scratch repository's `chantier/server.json`.
- `chantier serve --restart` is not that stop: it stops the surface's board and then serves again.
- Floor 10 (never stop a process by name or pattern) and `worker-shell` (no `sleep`) stay as they
  are; `server.stop` is neither.

## What changes

One file, `skills/chantier/references/topics/verifier-scratch.md`. `verifier.md` is not touched:
none of its sentences becomes false, and the topic is already named for the case. Add, after the
paragraph that ends "You remove it at your end.", a short section "A board you start":

1. Start it over the scratch project only, as the topic already requires, with `--port 0` and
   `--stop-idle` (so a board that is somehow left runs for at most about 30 minutes with no client,
   a net and not the rule).
2. Keep its address and key from the line `serve` prints; never write the key (or the link with
   it) into `verify.md`, a note or any file of the CR's folder: quote the stop call with `<key>` in
   its place.
3. Before your reply, and before you remove the scratch folder, stop it with its own stop:
   `POST /api/v1/call/server.stop` with `X-Chantier-Board-Key: <key>`, to the address you started
   it at. Then confirm it ended: the `server` entry is gone from the scratch repository's
   `chantier/server.json` and the address no longer answers. Only then remove the scratch folder.
4. A stop that does not happen (a 409 because a command runs, no answer, a refused key, the entry
   still there) is a refusal: report it to your Driver with its exact text, the board's address and
   its PID (from `chantier/server.json`), leave the scratch folder in place, and kill no process
   and run no `sleep`; the user stops it by hand. This is the same route as the board's own
   `serve --restart` refusal (`board/restart.py`, `by_hand`).

Keep the section short: the verifier brief's size is guarded by `BRIEF_BYTES["verifier"]`
(`tests/test_brief_bytes.py`, 5,500); a topic is read on demand and is not part of it.

No flag, no new command, no PID kill: nothing in `src/` changes. No `AGENTS.md` change: its rule
that the CLI stops no process but the session's own board and watcher on the user's yes governs
the CLI and the Chief of Staff's sync, not a Verifier's call of its own board's published stop.

## Decisions of `02-answers.md`

- Answer 1 (the owner, 2026-12-01): a Verifier's throwaway board stops when the Verifier ends and
  never outlives it. Destination: running batch batch-33.
- Defaults for the night (the Chief of Staff's, on the owner's "Stop les questions"; points
  below marked "taken for the owner" use them):
  - Use the existing means: the Verifier stops the board it started with `server.stop` and its
    key before it ends, and starts it with `--stop-idle`. No new flag, no PID kill without a
    measured need. (Sections 1 and 3 above.)
  - It goes after CR-517 (which edits `verifier.md`); if it touches more than `verifier.md` and
    `verifier-scratch.md`, after CR-521. This change touches `verifier-scratch.md` only (plus its
    test), so it goes after CR-517.
  - A card sentence only where an old one becomes false (so `verifier.md` stays as it is); an
    `AGENTS.md` edit only where a rule becomes false (none); tests parametrized in existing files
    within the 30 s allowance of `just test`; a cause that stays unfound after a time-boxed look is
    said in Known gaps, and the rest ships.
  - Taken for the owner (not in the answers, said here): step 2 (the key stays out of the CR's
    folder, applying the existing rule that no secret goes in a CR folder), step 4 (what the
    Verifier does when the stop fails: report, not kill).

## Out of scope

- Any change to `chantier serve`, `server.stop` or `--stop-idle` in `src/`, or a new flag.
- A kill of a process by PID or by name (floor 10), by a Verifier, a Driver or the CLI.
- Why the batch-30 board outlived its Verifier beyond the card's silence: nothing in the code
  starts a board for a Verifier; the card never told it to stop one. A deeper cause, if the
  Verifier's host ended it with its child running, is not looked for here (Known gap, if the
  Driver's time-boxed look finds none).
- Other roles' processes (a Driver's background shell, a watcher), and the Chief of Staff's own
  board.

## Evidence

- A structure test, one parametrized case added to an existing file (`tests/test_help_topics.py`
  or the file that already reads `verifier-scratch`): the topic's text names `server.stop`,
  `--stop-idle` and `X-Chantier-Board-Key`, and each of these exists where it is read at the head
  (`server.stop` in `board/api/protocol.py`'s ops, `--stop-idle` in `declare/serve.py`), so the
  card cannot drift from the code. It reads the shipped files, not copies.
- The Verifier's real run at the pushed head, in its scratch project under `work/scratch` on
  Windows: start `serve --port 0 --stop-idle` there; attempt to rename the scratch folder while the
  board runs (refused, the WinError 5 of batch-30); call `server.stop` with the key as the topic
  says; the `server` entry goes and the address no longer answers; the same rename now succeeds.
  The commands and outputs go in `verify.md` with the key replaced by `<key>`.
- `just check` passes; no `just eval-dry-run` (no change under `src/` or `evals/kit/`); no long
  gate (cards only).

## Open questions for the Chief of Staff

1. A board the Verifier cannot stop (step 4): does it change the verdict? Taken for the owner: no,
   the verdict follows the claims, and the report names the board; say if a left board must
   be `NOT VERIFIED`.
2. `worker-shell` says "Run no `sleep` and no background shell", and a Verifier has to start a
   board in the background by its host's means. Does the card say where a Verifier may start a
   background board (CR-517 rewrites the shell topics)? Taken for the owner: this change adds no
   such wording, and follows whatever CR-517 leaves for a Verifier.
