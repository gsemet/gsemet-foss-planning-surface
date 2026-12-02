# The board and hub survive the watcher's Monitor expiry on T3 Code

On T3 Code the board and the forge hub go down at each expiry of the watcher's Monitor (30 minutes). Eval run 6: six board PIDs over the run (one per Monitor); at each expiry `status` said "forge hub: none running" while "foreman watch: running", so no forge event reached the Foreman until the operator re-armed. The host row `run-watcher` therefore stays untested. Probable cause (not proved): `hub/feed.py spawn()` starts the board with CREATE_NEW_PROCESS_GROUP and CREATE_NO_WINDOW but no breakaway from the Monitor's job, so the host kills it with the watcher.

Fix:
1. Prove the cause on Windows with T3 Code's Monitor (a small test of the spawn, then the real expiry) and record it in the CR's notes.
2. Start the board and the hub outside the watcher's job on Windows (breakaway), so a board survives a watcher's end; a hub or board with no client still stops by its own 30-minute rule.
3. The `run-watcher` row says how to re-arm before the expiry (an overlap the watcher's lock allows, or the way that works), and the row turns `proved` only after a real run shows the board up across an expiry.

`just check` on the three systems; the fix is tested on Windows.
