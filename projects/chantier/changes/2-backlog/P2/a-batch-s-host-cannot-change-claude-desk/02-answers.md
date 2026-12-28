# Answers

User, 2026-12-28: marked for the running batch from the Board, after their standing word that only impactful questions come to them, the rest settled with a Fable advisor.
Destination: running batch batch-38 (board).

Scope (Fable advisor, accepted by the Chief of Staff):
- The batch's host moves when a Foreman claims the batch from another host (`foreman` claim, host detected differs): record it, log it, print one line. No new command.
- On T3 Code, `foreman transcript` records the session's own id, as `foreman set` does, so its watcher is the Foreman's.
- `ClaimRecord` gets the host and each Foreman stint is priced by its claim's host; old records default to the batch's host. Included: without it a moved batch may not close.
- The frozen playbook is kept; timing is re-read for the new host; a warning when the new host has no model list. Models stay the user's lists.
- One parametrized test: claim on another host, then the rows, the watcher key and the cost.
Out: Drivers still running on the old host (the new Foreman restarts them), Copilot as a target, a Chief of Staff changing host in direct mode, the write guard for `delegate_task` children, the Driver model read-back.

Spec critic: yes, the CLI's behaviour across several areas, cost included.

Spec-writer's open questions (settled by the Chief of Staff as not impactful):
1. `brief foreman` and `host start-foreman` use the calling session's host when it differs from the batch's (without it the Foreman cannot be started the new host's way).
2. "No model list" means the user's files set no model for the new host.
3. The gap in the Chief of Staff's own cost after a move is accepted and written in Known limits.
