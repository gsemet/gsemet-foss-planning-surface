# Fix the six delivery scenarios that differ after the okf-schema 0.20 switch (P1, next batch)

Owner's word (2026-12-18): accept the gaps for 1.18.0 and file a fix CR in P1 for the next batch.

Source: PR #747 (CR-642) "Known gaps" and the before/after report in `intake/deliv-gaps-before-after.html` (before = 4d98eed4, after = 531ed6eb; no username or path in it).

Scope, per the report's recommendations (to confirm at the grill, one SwRS rewrite needs the owner's word):
- DELIV-001 S1: ask okf-schema (a 0.20.1, through their CoS, on their owner's word) for line numbers and a highlighted marker line in code excerpts; until then note the current output as a Known issue in the SwRS.
- DELIV-001 S3 and DELIV-011 S2: reword to say the build stops with "The requirements chunks are missing…" / "this file is not an okfreq report manifest" (exit 1). The "unreadable marker file left out" clause of S3 was not reproduced: check it.
- DELIV-014 S3: accept; put the scenario's test marker on a test of the okfreq chunks step; update the Verification notes.
- DELIV-036 S2: reword: the "waived" badge only exists in the coverage mode `linked-swrs-and-acceptance-paths` (the project uses `linked-swrs-and-validation-test`); no StRS uses an exemption today. Test the variant without a trace file.
- DELIV-008 S4: reword to "rounded to the pixel"; put the S4 test marker back with an 85 % check and the 0.5 px tolerance (it checks 80 % now); no test covers "no text overlaps" any more.
- Marker losses: DELIV-001 S4, S6, S7, DELIV-008 S2, S3, DELIV-009 S3, S4, DELIV-010 S1, DELIV-014 S2 have no test marker since CR-642: restore a test or declare the gap.
- The Verification notes of eleven delivery SwRS still name deleted viewer tests: update.

Requirement text changes are contract changes: the owner approves each rewrite. Release 1.18.0 names these gaps in its notes.
