# The end-of-batch cleanup runs from pause and clears merged CRs' agents

The CLI's end-of-batch cleanup of merged CRs' worktrees and branches did not run in eval run 6 (stack batch, T3 Code): after the last `order merged` the batch printed "not paused: stack driver ..."; the steering session then cleared the stack agent and paused, and `pause` does not call the cleanup; every merged CR still recorded its `agent`, so the cleanup answered "kept: agent ... still held". The Foreman removed the five worktrees by hand with `--force`. Two folders also stayed undeletable: orphaned probe servers (`python -m shelf`) started by Verifiers held the worktree's `.venv\Scripts\python.exe` on Windows.

Fix:
1. The cleanup also runs from `pause` and from `agents set stack -` once every CR of the batch has ended.
2. `order merged` clears the merged CR's recorded `agent`, so no card line is needed.
3. The Verifier's card says to stop the probe app it started, through the host's `stop-own-background-task` row, before it records its verdict; the t3code row says how.
