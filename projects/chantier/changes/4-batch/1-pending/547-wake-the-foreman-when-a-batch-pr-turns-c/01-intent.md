# Wake the steering session when a batch PR turns conflicting, so its Driver rebases it

Today the forge hub tells the steering session of three things only: a merge the record does not
hold, a CI turning red on a PR ready to merge, and a wait the forge shows met (`AGENTS.md`, the hub
paragraph). A PR of the running batch that stops being mergeable because of a conflict tells
nobody: the board's PR reading classes it "conflicting" (`board/prs.py`), but no journal line is
written, so no watcher wakes. The owner found it by asking whether the Chief of Staff is told.

The owner wants the hub, and the surface server it lives in, to watch for that: when an open PR of
the batch becomes conflicting with its base, a journal line is appended, the steering session's
watcher carries it, and the steering session has the CR's Driver rebase the branch (the existing
rebase route: rebase only, `--force-with-lease`, the CR's own branch).

Scope: the hub's read of the batch's PRs (the conflict state), the journal line and its schema,
the watcher lines for the Chief of Staff's and the Foreman's watchers, what the Foreman does on it
(a cards change), the `AGENTS.md` paragraph that lists what the hub appends, and the published
API's docs. Out of scope: a Driver watching the forge itself, any merge, and the Chief of Staff
settling a conflict. The owner's words are in `intake/request.md`.
