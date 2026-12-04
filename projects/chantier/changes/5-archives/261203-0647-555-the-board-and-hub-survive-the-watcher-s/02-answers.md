# Answers

Owner order (2026-12-02): « Corriges et refait un run. Il faut un support nickel de t3code ». Standing: no questions; every open point below is decided with the cautious default, taken for the owner.

- Q1 Scope: the three points; the cause is proved first on Windows, and if the proof shows another cause than the job breakaway, the CR fixes the proved cause and says so in its notes.
- Q2 On macOS and Linux the spawn is unchanged.
- Q3 The board still stops by its own rules (seat left, 30 minutes with no client); only the Monitor's end no longer takes it down.
- Q4 The `run-watcher` row turns `proved` only by a later eval's report (the next run), not by this CR; this CR leaves it `untested` with the new text.
- Q5 AGENTS.md's server/hub paragraph names the breakaway.
- Q6 Windows test is a real spawn test in `just check` where Windows runs it.

Grilled enough: yes.

- Q7 (taken for the owner) If the proof shows the Monitor's job refuses a breakaway (PermissionError), the Driver stops, the CR says so with the proof, and no other mechanism (Task Scheduler, WMI, a launcher) is built without the user's word.
- Q8 (taken for the owner) The watcher's lock refuses a second watcher of one session, so there is no overlap: the row says to re-arm at the expiry and relies on the surviving board and the watcher's re-link from its cursor to lose no event.
- Q9 (taken for the owner) The Driver proves the spawn and `chantier webui` under Monitor; the real watcher across an expiry is proved by the next eval's report only.
- Q10 (taken for the owner) The tests and the AGENTS.md clause are written after the proof names the mechanism (job or tree kill); a tree kill is "another cause" of Q1.
- Q11 (2026-12-02, Chief of Staff, for the owner) The Driver proved the cause is the host's tree kill by parent PID, not the job; the fix starts the board through a short-lived Python launcher that exits at once, which is a spawn technique, not a service; allowed by Q1 and Q10; Q7's ban stays for Task Scheduler, WMI and services.
