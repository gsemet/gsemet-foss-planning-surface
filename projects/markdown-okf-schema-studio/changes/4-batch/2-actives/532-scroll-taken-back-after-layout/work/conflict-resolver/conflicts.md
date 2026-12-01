# CR-532 rebase onto origin/main (abd7bc9c)

Three commits replayed, no merge commit. New heads: 8491c899, eae95687, 87411750.

## Commit 1 (5f2f3bb8 -> 8491c899): package.json

- Hunk `test:breakout` and `test:viewer-graph` (scripts): origin/main added `out/test/site/siteLayout.browser.test.js`
  at the end of `test:viewer-graph`; the CR added `out/test/page/readerScrollInChromium.test.js` at the end of
  `test:breakout`. Kept both: `test:breakout` with `readerScrollInChromium`, `test:viewer-graph` with `siteLayout.browser`.
  No BOM before or after; JSON parses.
- `test/build/test_workflows.py` (merged without conflict) lists the six chromium files, ending with
  `readerScrollInChromium`, and asserts `test:breakout` ends with them: it agrees with package.json.

## Commit 2 (dc1b9e57 -> eae95687)

- CHANGELOG.md, `## Unreleased`: origin/main added the CR-531 line, the CR added the CR-532 line at the same spot.
  Kept both, CR-531 line first, then CR-532, then the CR-526 line.
- requirements/tiers/log.md, `## 2026-12-01`: origin/main added the CR-531 entry, the CR added the CR-532 entry
  at the same spot. Kept both (CR-531 first, a blank line, CR-532), the CR-526 entry after.
  No BOM before or after.

## Commit 3 (91dbb357 -> 87411750): no conflict.

## Fast gate

Command as run, in the worktree, in the foreground: `just check`
Result: pass (exit 0, 9m29s); no failing line; the working tree was clean after it.
