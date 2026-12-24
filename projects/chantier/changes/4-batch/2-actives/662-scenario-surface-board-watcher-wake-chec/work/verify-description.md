# Description pass of CR-662, PR 707

Result: NOT VERIFIED
Head: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b
Failed: claim 3, decision D1 of `02-answers.md` is dropped from "Autonomous decisions"
open: claim 3

Judged: the posted title and body of https://github.com/gsemet/chantier/pull/707 at head 7beae20. The full pass is in `verify.md`.

## 1. It renders. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `gh api repos/gsemet/chantier/pulls/707` with the `full+json` accept header: the
headings, lists, six task boxes and the Details fold render. No image, so no look. `gh pr view 707 --json body`
piped to `diff --strip-trailing-cr -B - work/pr-body.md`: identical. `headRefOid` is the worktree's HEAD.

## 2. It matches the diff. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `git diff 312e962 HEAD` read whole: the fourth field (`times.py`, `lines.py`,
`watch_net.py`, `__init__.py`), the 600 s bound, quiet 20 s (`QUIET_S = 20.0`) with a journal wait after each
merge, one `ended()`, `EVENT_WAIT_S = 120`, the net test cases, the README line. `tests/test_watch_stream.py`
only moves an import. No claimed change is missing; no delivery is left out. The scope of the "120 s" bullet
is too wide: see Wording.

## 3. Decisions. Fails

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `02-answers.md` holds two decisions taken without the owner, D1 and Q1, "reviewed
at the PR", and says "The PR description lists these for the owner". "Autonomous decisions" lists Q1 only.
D1 (the watcher-wake checks wait on the event with a generous timeout, no assertion is weakened or removed) is
nowhere marked as a decision: its content shows in the Summary and Deliverables as plain facts, so the owner
cannot tell it is open to review. "Human decisions" is rightly absent. No `issue:` line, so no ticket is owed.

Fix, one bullet more under "Autonomous decisions":
"The watcher-wake checks wait on the event with a long timeout, and no check is weakened or removed: taken as
the default, since the change was not discussed beforehand."

## 4. Stated facts have a proof. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b.

- 399/413 and 413/413, the two named failures, the paused-batch check passing at the base: `verify.md` claim 2.
- Four test cases failing on the previous sources: claim 1. No label or expected value changed: claim 3.
- Without the fourth field nothing changes: claim 4.
- "seven of its nine units ... no check reported": `gates/20261224-001104.log`, 7 units "timed out 0/0",
  `qa-driver` and `gitlab` over budget with their checks. "99% CPU" is not in that log: its only record is the
  Driver's note in `log CR-662` (2026-12-24T01:07:50Z).
- "3703 passed, 21 skipped": `coder/gate.log`, last lines, exit 0.
- "waited for 120 s instead of 20 s": the diff moves the default of `BoardProc.line()` from 20 to
  `EVENT_WAIT_S`, and `line()` only reads the queue, so a process exit does not end it. The retry is the
  `for attempt in range(2)` step of `scenario/run_scenario.py` at line 4749.
- "takes a few seconds more": the quiet goes from 4 s to 20 s in that step. CI's unit time shows no rise that
  can be told apart from noise: 543.1 s at `312e962` (job 158976130186), 508.4 s at `7beae20` (job
  159088529954).
- Review: the Driver's notes "r1 inspector approved at 1c95153" and "move 851cb37..7beae20 (clean rebase)
  inspector approved at 7beae20". Verified: `log CR-662`, verdict VERIFIED at 7beae20.
- CI green: `gh pr view 707 --json statusCheckRollup`, 8 of 8 SUCCESS.

## 5. Gaps. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. The one `**UNVERIFIED:**` claim of `verify.md` (claim 8) is there, as are the
paused-batch check and the reviewer's minor finding (`inspector-r1.json`). `before-after.md` names no pair
left uncaptured. No `STALE` mark is left ("stale bound" is the feature's own word).

## Wording

Wording: Summary: "so the watcher's net asks for another read" -> "so the watcher's fallback check asks for another read"
Wording: Deliverables: "so a slow read brings no extra net line" -> "so a slow read brings no extra `watch: forge check` line"
Wording: Deliverables: "and waits for things that must happen are bounded at 120 s" -> "and a watcher's start line, journal lines and end are waited for up to 120 s"
Wording: Impacts: "takes a few seconds more" -> "takes about 16 s more"
Wording: Test plan: "passed (3703 passed, 21 skipped) before the commit" -> "passed (3703 passed, 21 skipped) on the change before its commit, on base `1c95153`"
