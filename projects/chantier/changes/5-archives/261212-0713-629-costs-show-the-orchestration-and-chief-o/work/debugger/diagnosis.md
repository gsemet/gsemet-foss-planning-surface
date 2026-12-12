# Diagnosis: scenario fails at a22c3c42 (2 checks, one cause)

Cause: this CR's change, not flaky. Both failing checks assert `"at least" not in "\n".join(out)` on the
whole `cost` output (scenario/run_scenario.py, `unpriced_model`, ~lines 5621-5634). The CR adds a
Chief of Staff share line. In that fixture the Chief of Staff's steering has 1 call without a time
(transcript lines 1999/2010: "Chief of Staff, steering the batch ...: unknown (1 calls without a
time, not placed)"), which the spec (03-change-spec.md l.121-125, cost-shares-S7/S3) makes a floor at
zero: `Chief of Staff (outside the budget): at least 0% of the batch's spend (calls without a time)`
(shares.py `chief_share` / `_text`). The word "at least" is now in the output although the batch's
dollar total is priced and exact. Everything else in the failing output is right: `batch-01: $2.621
over 96 model calls`, Foreman/Driver/Worker lines with no floor, the Orchestration line 88%.
The same line (at least 0%) already shows in the earlier passing steps (l.1670...), so it is
fixture-wide, and the pre-existing check could not have seen it on origin/main (no such line there).
The first failure is the $0.003 step; the second ($0.006 dated id) fails identically. The totals
asserted (+0.003, +0.006, call counts 97/96) are in the printed lists and hold.

Fix (scenario only, no product change; the output matches the spec):
In both checks replace `"at least" not in "\n".join(out)` by a test on the batch's own lines, e.g.
`"at least" not in "\n".join(ln for ln in out if not ln.startswith("Chief of Staff"))`
(or `"at least $" not in "\n".join(out)`, the money floor wording; the share floor reads `at least N%`).
Prefer the first: it keeps the claim "the batch's figures are not a floor" and tolerates the Chief share.
Optionally also assert the Chief line is present (it is: `at least 0% ... (calls without a time)`).

Reproduce: `uv run --script skills/chantier/scripts/chantier... ` is not needed; `just scenario` in the
worktree, or read the transcript scenario/results/scenario-20261212-021023-29876.md l.1999, 2010.
Not run by me: the fix (I change no file); the proof is the transcript.
