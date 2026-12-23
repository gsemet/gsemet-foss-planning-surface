# CR-668 rebase conflicts
result: rebased a9d8eadb onto 35c5321b (from 2435df0c), head e21e5d1f6f97ce88ce1dcaec8d4883abe5b7b6fe, tree clean
gate: `just check` RED, one step: release-tests, 10 failed / 884 passed, all in test/build/test_copilot_plugin_publish.py
  ("Cannot open shim file for read", Node run through the scoop shim); every other step passed, unit 8329 tests, 0 fail
rerun: `fnm exec -- uv run --no-sync python -m pytest test/build/test_copilot_plugin_publish.py -q`, 22 passed
evidence 1-3: inFileReadCost 3/3; test/core/comments + textRetargetComments 677 tests, 676 pass, 0 fail, 1 todo (CR 617)
note: the new base does not contain CR-663 (909d0918), which the old base did; the CHANGELOG figures of CR-668
  (1730 ms, was 6143 ms) were measured on the old base and were not remeasured
open: none

## CHANGELOG.md, ## Unreleased

- Base side: added the CR-661 and CR-666 lines above the CR-665 line; the CR-663 line is not there.
- CR-668 side: added its `perf:` line above the CR-665 line.
- Choice: kept both. CR-668's line is first (newest), then CR-661, CR-666, CR-665, text unchanged.
  The CR-663 line stays out, as on the base.

## requirements/tiers/log.md (merged without conflict, one hand edit)

- The automatic merge put CR-668's heading directly under CR-666's last bullet. Added the blank line.

## Gate and evidence details

- Before compiling, removed the ignored `out/src` and `out/test`: they still held compiled tests of CR-663,
  whose sources are not on the new base.
- Evidence 3: `git diff 35c5321b HEAD -- test` shows only the added inFileReadCost.test.ts.
- Not run: the red-on-base check of the cost tests against 35c5321b, evidence 4 (Save before and after),
  `just preflight`.
- Logs beside this file: `just-check.log`, `release-tests-rerun.log`.
