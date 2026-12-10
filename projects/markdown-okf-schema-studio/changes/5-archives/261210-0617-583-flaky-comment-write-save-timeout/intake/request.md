# Fix the comment-write save timeout of the integration run

# Fix the comment-write save timeout of the heavy integration run

The step `comment-write` of the CI job `integration (1)` fails with "Timed out waiting for the save to finish." It has failed several times on 2026-12-09, on CR branches and on main (run 48402213250 at 3c7d21ca, step failed after 24.6 s; handleSaveError "Unable to write file" lines precede it in the log). The release 1.16.0 needs every heavy job green at the head of its stack, and a flake that is red twice counts as red, so this blocks the release.

Wanted: find the root cause with evidence (the CI logs of the red runs; the Debugger's earlier diagnosis on CR-581 is a starting point), and make the step pass reliably without weakening what it proves. If the cause is in the test or its harness, fix it there. If the cause is a real product defect (a save of a commented document that can fail or hang for a user), fix it when the fix changes no user case and no performance, and report it; when a fix would change behaviour, stop and report.
