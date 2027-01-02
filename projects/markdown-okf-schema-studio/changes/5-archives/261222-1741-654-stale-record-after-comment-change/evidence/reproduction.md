# CR-654 reproduction record (Verifier, head ac904d2f37c8cd51d6f48c5c05e7f1a8efd7cca3)

Outcome: not reproduced. Every sequence of spec 4.1 gives a page equal to a preview opened on the same text. No change in `src/`.

Source: `test/integration/staleRecordAfterThreadChange.test.ts` (`SEQUENCES`, `play`). Each sequence: open the side preview on a 120-section document (blank runs after sections 10, 40, 100; section 30 holds a plain paragraph after its own), create a comment on "enough words" of paragraph 30 (previewCommentCreate through the real host), optionally delete it, replace the whole buffer with the edit text, read the path from the `message` events the page received (`previewContentPatch` with a `delta` field = delta, without = whole content), assert `threadChangeFallbacks` is 0 and no new frame document, assert the `data-line` of paragraph 60, then dispose the preview, reopen on the same text and compare every element carrying a `line`/`block` attribute or a tab/radio `id`/`for` (every top-level block, in edit mode the blank-line blocks and insertion bars too).

Run by the Verifier at the head, local real VS Code window, `STUDIO_REAL_INPUT_SCENARIO=stale-record-after-thread-change npm run test:integration -- --trusted-only`, EXIT=0 (full output: `verifier-green-integration.txt`):

| Sequence | Path taken | Compared | Result |
| --- | --- | --- | --- |
| 1: comment, then edit bringing the blocks back | delta | 480 elements | equal to a loaded page |
| 2: same, last chunk changed too | full (whole content) | 480 | equal |
| 3: comment deleted, then edit bringing thread and blocks back | full | 480 | equal |
| 4a: sequence 1, edit mode on, blank lines and bars | delta | 513 | equal |
| 4b: sequence 3, edit mode on | full | 513 | equal |
| 4c: sequence 2, edit mode on | full | 513 | equal |

The same six lines appear in the heavy CI run 51004588026 (head ac904d2f, conclusion success), job `integration (1)`, log at 2026-12-22T08:00:47Z.

Chromium pins (default CI), `node scripts/node-test.mjs commentthen out/test/host-web/commentThenEditInChromium.test.js` after `npm run compile`, `npm run bundle`, `npm run bundle:web-host`: 5 of 5 pass (`verifier-green-chromium.txt`), 10 runs in a row EXIT=0 5 pass (`verifier-chromium-10-runs.txt`). The two new cases fix `path: "full"`.

Deliberate defects (src reverted after each, `git diff --stat -- src` empty):

- Defect 1, `followThreadChange` renumbers the record positions with an empty line map (positions left as they were): Chromium 2 of 5 pass, 3 red (created and deleted by delta; created then edit back; first-and-last-chunk whole case) (`verifier-defect-chromium.txt`); integration red at sequence 1, `'483' !== '477'` (`verifier-defect-integration.txt`).
- Defect 2, positions renumbered only for positive shifts (a deletion leaves them): Chromium 4 pass, 1 red, the deletion-in-place whole case (`verifier-defect2-chromium.txt`).
