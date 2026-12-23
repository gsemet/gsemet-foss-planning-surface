
Held by the Griller thread mcp:58a09480-1a5c-4d91-b153-322af0d8b8d6 (2026-12-22): related items go to it, not to the batch.

Short name: `cycle-40`

Chief of Staff note (2026-12-22), material for the grill: CR-662's perf hour could not start because local `just preflight` (22:02) and `just check` (22:15) from other Drivers kept the machine at 100 %; those Drivers stayed in one turn for over an hour, so the Foreman's HOLD messages sat unread (times as the Foreman reported them).
More (same night, Foreman): three local gate trees were stuck at `just unit` (started 19:33, 22:02, 22:15; the first for 171 min) with their Chromium children.

Measures behind the questions: `evidence/measures.md`.

1. cycle-40-Q1: **Number of CRs.** A. Two CRs: this one, "the CI of a pull request in 10 minutes", and a second one, "the local check ends on Windows, and no push for a single line" (owner, 2026-12-23).
2. cycle-40-Q2: **Meaning of "CI 10 min max".** A. Median of 10 minutes at most over 5 pull request runs with the visual stage, none above 12. No test is removed: the work is spread better, with a few more jobs.
3. cycle-40-Q3: **Local gate before the push.** A. The repaired `just check`, once before the push; the green pull request CI at the same commit counts as `just preflight`. The owner agrees to the change of section 4 of the constitution this needs (second CR).
4. cycle-40-Q4: **Agent cycle, which lives in chantier.** B. No ticket: this work is limited to this project. The Verifier running beside the CI and a short path for documentation CRs are therefore not covered, and the 40-minute total is not guaranteed by these two CRs.

Chief of Staff, relaying the owner (2026-12-23): "the CI to optimize is Studio's". The specification targets the CI of markdown-okf-schema-studio, with measured before and after times. Nothing moves to chantier.

5. cycle-40-Q5: **Grilled enough?** A. Specify, for the running batch, on the restatement of 2026-12-23: spread the visual and equality tests better, explain the cost of the `diagrams` document, relieve `static` and `static-windows`; no check removed; proof by measured times before and after, job by job. A normal change request is any but a release, a study, a campaign (performance or pruning), a wide refactor, or a change that needs the heavy run.
   Destination: running batch batch-16.

Spec critic: yes. It changes the shared CI every pull request goes through, over several areas; a lost test would pass unseen.
