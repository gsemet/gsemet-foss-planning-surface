# Before and after, CR-639 (made-up demo copy, clock 2026-06-18T10:30:00Z, light theme)

Before: 0e1b3d7 (base, detached worktree). After: 34507ea. Script: capture639.py (this folder).
The demo copy is edited in a temp folder: batch-03 set to paused; "waits" removed for the nowaits set;
dark-mode-admin gets a specification and is marked by a real drop on the lane (both sides).

| Pair | before | after |
| --- | --- | --- |
| Triage, laptop and phone, one CR marked | evidence/before/triage-marked-{pc,phone}.png | evidence/after/triage-marked-{pc,phone}.png |
| Batch, paused, CRs waiting, Kanban (fill tab) and Graph, laptop and phone | evidence/before/paused-waits-{kanban,graph}-{pc,phone}.png | evidence/after/paused-waits-{kanban,graph}-{pc,phone}.png |
| Batch, paused, none waiting, Kanban and Graph, laptop and phone | evidence/before/paused-nowaits-{kanban,graph}-{pc,phone}.png | evidence/after/paused-nowaits-{kanban,graph}-{pc,phone}.png |
| Real-browser drop (claim 6), after only | n/a | evidence/after/browser-1-marked-pc.png |

Not captured: the banner variant "No CR is ready" (a paused batch with no pending or ready CR): covered by the Node render test only.
Looked at (opened as images): the after Triage laptop and phone, the before Triage laptop and phone, the after and before paused-waits Kanban laptop, the after paused-waits Kanban and Graph phone, the after paused-nowaits Graph laptop and phone, browser-1: no username, no home folder. The capture helper also scans each page text for the login name and home folder before writing. The others were not opened one by one (same pages, same demo data).
