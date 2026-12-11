# CR-594: rebase on origin/main (98d3a4e9), CR-593 commits dropped

`git rebase --onto origin/main c09fbf1f`, finished. New commits: 4991cd1c (was b3cb3e13), 840111ba
(was b068eef1). Nothing pushed.

## Conflicted hunks (commit b068eef1)

- `package.json`, `test:breakout`: kept both. Main's `codeBlockRightMargin.test.js` (CR-608) stays
  after `codeBlockBreakout.test.js`; this CR's `renderWorkerInChromium.test.js` stays last. The
  `check:browser` script merged without conflict.
- `test/build/test_workflows.py`, `chromium_files`: the same union, in the same order.

## Auto-merge defect, fixed but NOT committed

- `requirements/tiers/log.md`: in 4991cd1c the merge dropped the blank line between the CR-608 and
  CR-594 entries. `requirements-lint` and two tests of `test/build/test_requirements_log.py` failed on
  it. The blank line is added in the worktree; this role may not commit. Commit it (a fixup of
  4991cd1c keeps both commits clean) before the push: 840111ba alone fails the fast gate.

## Fast gate

`just check` (log: `check.log` beside this file).

- At 840111ba: FAILED (release-tests, requirements-lint), on
  `requirements-log: line 14: a heading needs exactly one blank line before it`.
- At 840111ba plus the uncommitted blank line: `check: passed`, every step passed.
