# CR-673 restack onto a81680c2 (CR-671)

result: rebased, no conflict stop; new head 5ea21cce (was 462e7ae4), 3 commits above a81680c2; not pushed
fix: union-merge duplicate of the CR-674 log entry removed by dropping 8c051231 (`git rebase --onto 5ea21cce 8c051231`)
log: `requirements_log.py --check` passed; +10 lines over a81680c2 (CR-673's date heading and entry), no duplicate `###` heading
patch: outside the log, identical to 771f1f60..462e7ae4; range-diff marks the 3 kept commits `=`
gate: fast gate `just check` at 5ea21cce, run in parts (one call is too short for it); every part passed, see "Gate"
gate, failures seen: 2 in the first `unit` part, both passed (14/14) when re-run without the shard variable
open: none

## Hunks

No rebase stop, so no conflict markers. One silent union-merge defect:

- `requirements/tiers/log.md`, old commit 462e7ae4 "docs: put the requirements log in form" (8c051231 once rebased).
  Its old patch added one blank line between the CR-671 and CR-674 entries. On a81680c2 the CR-674 entry
  sits before CR-671's and already has its blank lines, so the union merge added a second copy of CR-674
  (8 lines). Choice: drop the commit, since nothing of its intent is left to apply. It touched only the log.

## Gate

Each command was run from the worktree at 5ea21cce; logs are in its `out/` folder.

1. `export STUDIO_STEPS_SKIP=unit; just check`: passed, 203 s (`out/check-no-unit.log`).
2. `export STUDIO_EQUALITY_SHARD=1; just unit`: exit 1, 8220 tests, 2 failures (`out/unit-shard1.log`):
   - `editEqualitySharding.test.js` "no shard set is the whole corpus" (`1 !== 15`): the test reads the
     shard variable set for this split.
   - `socialCard.test.js` "writeCardPictures draws a 1200 x 630 png": Chromium `Unable to capture screenshot`.
3. Those two files through `node scripts/node-test.mjs unit`, variable unset: 14/14 passed (`out/unit-rerun.log`).
4. The two `editEqualityInChromium.test.js` files (page, host-web) with shards 2, 3 and 4: exit 0, 0 failures
   (`out/unit-shard2.log` to `unit-shard4.log`).
