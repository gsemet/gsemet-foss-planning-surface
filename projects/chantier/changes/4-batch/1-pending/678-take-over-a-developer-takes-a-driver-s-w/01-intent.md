# Take over: a developer takes a Driver's work by hand

The user's request (2026-12-12): think about how a developer can take over a Driver's work, for example when the Driver is blocked or goes into too many iterations. A reflection CR, parked in P2 and not specified yet: grill it before any work.

What the developer needs, in the user's words:
- Take a checkout on their own machine and carry on from where the Driver is.
- Recover the documents from where the Driver stands (the CR's folder, the notes, the report, the plan, the state of the branch and the worktree).
- On the same PC as chantier: be able to talk to the session, or at least read its logs.
- Not on the same PC: be given an archive of the logs (and of what the first point needs).

Open questions for the grill (none decided): what "take over" does to the CR's record, its lease and its Driver (the Driver stops, hands the unit back, or keeps running read-only); how the work comes back to chantier afterwards (the developer pushes the branch, the CR goes on from there); the shape of the archive and what it holds; what a profile (`chantier login`) already gives a remote developer; how it relates to `take --reclaim`, `lease`, `handoff` and the existing hand-back with no PR.
