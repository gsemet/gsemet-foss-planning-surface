# Answer 1 (the owner, 2026-11-22, from `intake/request.md`)

The pane shows « Merged (50 of 346) » across all batches but not the CRs merged IN the running batch, so a finished batch looks empty. Wanted: the CRs merged in this batch; the web board's URLs when a board runs; the state of the watcher and the surface server (running or not, PID, build); a few stats of the batch; maybe a small UI improvement.

# Answer 2, pane-Q1: the board's links (the owner, 2026-12-01)

« Les deux »: the pane shows both the read-only link and the private link with its key (it is the user's own screen).

# Answer 3, pane-Q2: the stats (the owner, 2026-12-01)

« Et ces informations doivent apparaître clairement dans le "status" »: the stats and the services state (the merged CRs of the batch, counters of merged, in progress and queued, spend or `unknown`, how long the batch has run, the watcher and the server: running or not, PID, build) appear in the pane AND clearly in `status`.

# Destination and defaults (2026-12-01)

Destination: running batch batch-33 (the owner: « On va faire … cr board pane »). Defaults, the Chief of Staff's cautious ones on the owner's word « Stop les questions » for the specification, taken for the owner and noted in the spec: the private link, with its key, appears in the pane only and never in `status` output (that output goes into session transcripts and logs: the key is never written there); `status` shows the public link; spend is `unknown` when not measured, never 0; a PR screenshot of the pane hides the user name, the home folder and the key (floor 8; AGENTS.md's pane screenshot rule); a card sentence only where an old one becomes false; tests parametrized in existing files. The item `cr-board-pane-opens-on-demand-welcome-me` is a separate CR after this one (same pane file).

# Answers to the writer's three questions (2026-12-01, the Chief of Staff, cautious defaults for the owner)

1. Yes: a folded (paused or finished) batch's title in the pane carries the counters (`15 merged of 18`), so it no longer looks empty.
2. Option (a): the watcher shows by its session id only; the server by PID and build. A PID in the watcher's lock (which changes the "empty lock" rule of AGENTS.md) is a later CR, named in Known gaps.
3. The line names `figures:`, `merged in this batch`, `server:` and `watcher:` are kept; the Driver checks every reader that parses `status` line by line (`status --since`, the Foreman) before it ships.

Spec is final; no critic run. It joins `after CR-540`.
