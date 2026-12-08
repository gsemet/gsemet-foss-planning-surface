# Answers

Owner, 2026-12-07: "Fix ces problèmes Windows", on the Windows problems listed as CR-558's gaps (this item).

Chief of Staff, scope:
1. Fix on Windows, with evidence: the drive-letter case comparisons (scroll-sync, standalone export, outside-root link check; a check that proves nothing on Windows must be made to prove something); the real input suite "Timed out waiting for the first block to reach the buffer"; EPERM removing temporary folders after a forced launch timeout; the reload suite still using /tmp; the hang watchdog, integration-run-end and check-runner tests timing out under load.
2. Items marked UNVERIFIED are reproduced first; one that does not reproduce is reported as such, not "fixed" blind.
3. A product bug found (not a test fault) is fixed here with its requirement update.
4. CR-558 (PR 630) is the base: it changes the same harness.
5. Out of scope: the stem index walking /tmp (leave a note), and the flaky tests CR-567 covers.

Chief of Staff, on the writer's questions:
6. Scroll-sync's next failure (runBlockNavigation, Anchor button not disabled): diagnose it; fix it if the cause is shown and the fix is contained, otherwise report it with the evidence.
7. Load timeouts: if shown to be slowness only, a timeout may be raised, quoting the measured time and the load; no larger rework of how these tests run processes.
8. In: the intermittent ENOTEMPTY when removing fixtures (same retry fix). Out: the UNVERIFIED "extension host unresponsive with the whole temp folder as workspace"; mention it in the PR.
9. Yes: a removal error after a failed suite is added to the suite's own failure, never replaces it (CR-563's helper may fit; do not depend on it if it is not merged).
