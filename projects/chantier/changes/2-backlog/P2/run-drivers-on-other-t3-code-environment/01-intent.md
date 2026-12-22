# Run Drivers on other T3 Code environments, allocated by the Foreman

Let the Foreman start a Driver on one of the environments linked to the user (for example a Mac, for an iOS project), so that one machine no longer carries every Driver and a platform-bound project can run where its tools are. The Board and the planning surface stay on the user's machine.

What the CR adds (scope confirmed by the user, `02-answers.md` Q37):
1. A Driver runs on a linked, reachable environment, chosen on the user's request or when the capability the CR needs (e.g. macOS) is not available locally; no choice by load for now.
2. The Driver's machine observes (head, clean, pushed, gate result) and the Board records: `gate`, `push`, `verdict`, `ship` and `handback` work with a worktree on another machine, with a worktree path per environment.
3. The brief is produced whole by a tool and the Driver fetches it itself; the write guard knows the Driver's folders.
4. An unreachable remote Driver, a lapsed lease while it waits, and differing clocks are seen and said clearly.

Out of scope: spec amendments against the round limit, taking over by hand, the floor 10 incident, the per-surface cap on workers (its own CR).

Evidence: `intake/request.md` (the user's words and the first study) and `02-answers.md` (a real trial, a Windows Board with a Mac Driver, CR-101 of an iOS project).
