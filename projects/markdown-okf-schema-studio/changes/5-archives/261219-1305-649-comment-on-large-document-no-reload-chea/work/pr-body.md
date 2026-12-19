## Summary

On a 2 MB document with review threads, saving a comment reloaded the whole page two or three times
per launch: the page needs 1.6 to 2.0 s to apply the thread update while the host waited only 2 s for
its answer, and a late answer ended in a dropped patch and a full page load (which also redraws every
diagram). Save was also slow (median 2950 ms) and so was the comment box (median 487 ms). This PR
removes the reload and makes both cheaper, with the smallest safe changes.

## Deliverables

- **No reload after Save.** The host's wait for the page's answer to a thread update is now 30 s,
  counted from the moment the update is posted to the page (and armed again when the change starts, so
  nothing awaited before the post can leave the page unrendered). When it ends without an answer, the
  fallback is the same as before: the current text renders and `threadChangeFallbacks` goes up.
- **Cheaper Save.** The comment plan reads the page's blocks and their line spans once per plan, not
  once per thread planned again.
- **Cheaper compose box.** The raw-copy numbering passes "inside chrome" down the tree: one test per
  element instead of an ancestor walk per text. Same order, edges, raw copy and selection.
- **Evidence in the campaign.** The `comment` journey of the performance campaign now reports
  `threadChangeFallbacks` per launch beside the full page document assignments (information only).

## Changes

- `src/session/features/threadChanges.ts`: own 30 s wait (`CONTENT_PATCH_APPLY_TIMEOUT_MS`) for
  `previewThreadChangeApplied` or `previewThreadChangeRefused`.
- `src/page/modules/commentPlanMemory.ts`: the eligible blocks and their spans are read once per plan.
- `src/core/mapping/rawCopyTree.ts`: `number(node, next, inChrome)`.
- `src/host-vscode/testHooks.ts`, `test/integration/perfComplex.ts`, `perfCampaign.ts`,
  `perfCampaignReport.ts`: the `threadChangeFallbacks` probe.
- Requirement SwRS-MDOKFSTUDIO-REVIEW-076 now says 30 seconds after the post (description, normative
  behaviour, S6) and has a new boundary scenario S13: the page answers after 3 seconds.

Campaign evidence (`just perf-campaign --journey comment --launches 3`, run at 0abd7b3, which differs from the head only by the changelog line; full page document assignments 0 and thread updates that fell back 0 in every launch):

| document | figure | before | after (median / p95) |
|---|---|---|---|
| 2 MB, 400 threads | Save to highlight | 2950 ms | 1671 / 2517 ms |
| 2 MB, 400 threads | Comment button to compose box | 487 ms | 215 / 259 ms |
| 500 kB, 100 threads | Save to highlight | 369 ms | 303 / 785 ms |
| 500 kB, 100 threads | Comment button to compose box | 113 ms | 57 / 68 ms |

Both 2 MB figures are still over their information thresholds (500 ms and 100 ms).

## Impacts

Saving a comment on a large document with review threads no longer reloads the page. No visual change.
The assertion of the S6 test (REVIEW-076) changed on purpose: its intent is the same (no answer in
time renders the current text and a late answer does nothing), but the wait it exercises is now 30 s
after the post instead of 2 s, because the requirement itself changed.

## Blast radius

Grade: **1**. Three local refactors and a longer host wait; a page that never answers now falls back
after 30 s instead of 2 s. A plain `git revert` restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code, shown at fa058a1): S13 (answer after 3 s), plan query count (1B), numbering probe count (2A), probe unit test.
- [x] Requirements: REVIEW-076 updated, markers moved with the tests, `just requirements-update`
- [x] Changelog: one `perf:` line under `## Unreleased` with the campaign figures
- [x] Local gates: `just check` at 0abd7b3: every step passes except the full `unit` step, which stalled on this loaded machine (targeted unit tests of the touched areas pass); the full `unit` step passes in CI at fa058a1
- [x] Review at fa058a1 (round 1 approved at 7cabd13, changelog round at fa058a1)
- [x] CI green at fa058a1 (including the heavy run)

## Known gaps

- The full `unit` step did not complete on the author machine (loaded); it passes in CI.

<details>
<summary>Internal references</summary>

CR-649 of batch-15; specification `03-change-spec.md`; baseline `docs/performance/2026-12-19-performance-analysis.md`.

</details>
