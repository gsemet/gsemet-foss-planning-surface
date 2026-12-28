# Description pass of CR-662, PR 707

Result: VERIFIED
Head: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b
open: none

Judged: the posted title and body of https://github.com/gsemet/chantier/pull/707 at head 7beae20, a short pass
on the failed claim 3 and on the reposted change. The full pass is in `verify.md`.

The change since the last pass: `diff --strip-trailing-cr work/scratch/pr-body.checked-1.md work/pr-body.md` shows
the five Wording lines and one bullet added under "Autonomous decisions", nothing else. The title is unchanged.

## 1. It renders. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `gh api repos/gsemet/chantier/pulls/707 -H "Accept: application/vnd.github.full+json" -q .body_html`:
headings, lists (the new bullet as its own item), six task boxes and the Details fold render. No image, so no look.
`gh pr view 707 --json body -q .body` piped to `diff --strip-trailing-cr - work/pr-body.md`: one trailing blank
line only. `headRefOid` is 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b, the worktree's `rev-parse HEAD`.

## 2. It matches the diff. Holds

carried from 7beae20: same head, no claim of a change added. The "120 s" bullet, too wide before, now names the
start line, journal lines and end, as `git diff 312e962 HEAD -- scenario/run_scenario.py` does (`line()`, `ended()`,
`until()` default to `EVENT_WAIT_S = 120`).

## 3. Decisions. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b. `cat 02-answers.md`: two defaults taken without the owner, D1 and
Q1, to be listed for the owner. The posted "Autonomous decisions" now has both. D1's bullet: "The watcher-wake
checks wait on the event with a long timeout, and no check is weakened or removed: taken as the default, since
the change was not discussed beforehand." It matches D1, and "no check is weakened or removed" has its proof in
`verify.md` claim 3. No decision is invented; "Human decisions" is rightly absent. No `issue:` line, no ticket.

## 4. Stated facts have a proof. Holds

Judged: 7beae20767dbd51fb79bdaae9defa4fbf2c46f4b, the reworded facts:

- "about 16 s more": `grep -n -A45 "slow = watch_times(quiet=20)" scenario/run_scenario.py` (line 2798): the two
  watchers of the step run side by side with a 20 s quiet instead of 4 s.
- "on base `1c95153`": `git log -1 --format="%h parent %p" 851cb37d` gives parent `1c951531`; the gate run before
  that commit is `coder/gate.log` (3703 passed, 21 skipped).
- CI green: `gh pr view 707 --json statusCheckRollup`, 8 of 8 SUCCESS.

carried from 7beae20: the other facts and checked boxes, same head and same text.

## 5. Gaps. Holds

carried from 7beae20: "Known gaps" is unchanged.

## Wording

None.
