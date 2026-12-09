# Fix the comment-write save timeout of the integration run

## Goal

The step `comment-write` of `integration (1)` passes reliably on CI, and still proves everything it proves today. The release 1.16.0 waits for it.

## What changes

1. Diagnose from evidence: the logs of the red runs (48402213250 on main at 3c7d21ca, the heavy runs of CR-581's branch, 48393570050 and 48398803751), the Debugger's diagnosis left by CR-581's rounds, the step's code and the save path of comment writes. Name the cause: what fails ("Unable to write file" in handleSaveError precedes the timeout), why, and why only sometimes.
2. Fix it where it is. Test or harness cause: fix the test or harness (wait for the right event, avoid the concurrent write), never a longer timeout alone, a retry that hides a failed save, or a dropped assertion. Product cause: fix it when no user case and no performance changes, with a test that fails before the fix, and say it in the CHANGELOG; otherwise stop and report with options.
3. CHANGELOG line (a "Test-only:" line when only tests change); `just requirements-update` when a requirement or marker moves.

## Out of scope

Other flaky tests; CI job layout; any change of a user-visible behaviour.

## Evidence

1. The cause, shown by a log excerpt or a reproduction.
2. `just check` passes; the PR's CI is green.
3. The heavy run of the branch is green, and `integration (1)` passes in two separate heavy runs (or two runs of the job) at the head.
