## Summary

In a large document, changing one word made the preview page do work for the whole document: it queried every block, read the layout of many of them and planned every comment thread again. After this change, an edit costs work for the block that holds the word. The page after the edit is the page a full render gives. Nothing new is visible: no command, setting, message or card is added or changed, and no gain of speed or memory is claimed.

## Deliverables

The patch now tells the features which blocks were added, removed or moved, and each feature treats those blocks only.

```mermaid
flowchart LR
  A[applyDelta: pairs the blocks of the changed range] --> B[change set: added, removed, moved, line shift]
  B --> C[applyAcceptedPatch]
  C --> D[initializeContent restore with the change set]
  D --> E[scan features: added and removed blocks only]
  D --> F[document-wide features: only when a block they use changed]
  D --> G[comment threads: only the threads whose block or quote changed]
```

Cost of one word changed in a block that holds a thread, with edit mode on and 100 threads, in a document of 250 blocks and in one of 1,000 blocks (Chromium test):

| Counter | Before, 250 / 1,000 blocks | After, 250 / 1,000 blocks |
| --- | --- | --- |
| Elements added, removed or changed | 120 / 420 | 24 / 24 |
| Elements returned by queries | 315 / 1,215 | 216 / 216 |
| Nodes the page walks under the content | 1,698 / 4,473 | 113 / 113 |

The "before" column is the same test run on the base.

## Changes

- `applyDelta` also returns the removed blocks and the kept blocks that moved; `applyAcceptedPatch` gives one change set to `initializeContent`, which gives it to the features. The first load and a patch with the whole content still treat the whole document.
- Scans of code blocks, figures, span colours, images, tabs, inline threads, link navigation, link hints, wide tables and `details` listeners visit the added and removed blocks. Link hints come from a record by target instead of a read of every link before the patch.
- The table of contents, heading folds, sticky headings, incoming changes, width mode, the block list of the scroll layer, the open `details` state, the diagram renderers and the read-only controls run only when a block they use changed. `previewIncomingChanges` with the same ranges does nothing when no marked block changed.
- Comment threads: only the threads whose block changed, that were not placed, whose quote sits in a changed block, whose anchor, target or orphaned state differs, that share a text with a thread planned again, or whose document markers surround a changed block are planned again. This holds for both passes that follow a patch. Reading the blocks and walking the content no longer cover the whole document for one thread.
- Blank-line blocks below an added line keep their element and take their new line number, like the insertion bars and handles.
- Requirements: the requirement on updating only the threads that differ is corrected (its two known issues), and the others that the touched files implement are read and kept true.

## Impacts

No visual change: the page after a delta equals the page of a full render (both edit-equality tests in Chromium, one deliberate defect turns four ordinary cases red). No reference image changed.

## Blast radius

Grade: 2. The change touches the shared patch path and many page features; each treats fewer blocks, so a missed block would show as a stale page after an edit. The equality tests, the counter test and the thread tests guard it. `git revert` restores the previous behaviour.

## Autonomous decisions

- An edit inside a block that carries an incoming-change mark may still cost a whole-document query. This is accepted as a second known limit and has no counter test.
- Blank-line blocks below an added line are treated like the insertion bars.
- The duration of the CI job that runs the new Chromium test is reported, and its timeout is not raised.

## Known gaps

- The 20 % margin on `commitToRender` (document `2m`) is not verified here. To run later: `just perf-campaign --document 500k,2m,comments --journey open,scroll,select,comment,type,live`.
- `stabilizeLayout` is unchanged: an edit that changes the height of the page still measures the wide tables, the width mode, the sticky headings and the table of contents again.
- An edit that adds or removes lines still reads and shifts the blocks below it (the line shift), and the check of the kept blocks in `applyDelta` still loops over the unchanged blocks; neither reads layout for a one-word edit.
- A blank-line block inside the changed span, next to a change, or with its editor open still places the blank lines again with a read of the whole content.
- An edit in a block with an incoming-change mark may cost a whole-document query.
- The CI job `visual` took 5 min 39 s at the final head, under the 7 min 30 s line. `visual-4` took 15 min 7 s (12 min 15 s on the starting head).
- **UNVERIFIED:** that the tests of the threads planned again and of the tabs and chips state fail or pass on the code before this step: they need the new change set, which the base does not have.
- The verification text of the requirements SwRS-MDOKFSTUDIO-REVIEW-044 (S6) and SwRS-MDOKFSTUDIO-WORK-015 (S17) names a test hook (`window.__okfPlanVisit`) that no longer exists and says the counter test has five counters where it has four; it is to be corrected before the PR is ready.

<details>
<summary>Details</summary>

## Test plan

- [ ] New or changed tests (they fail on the previous code): the Chromium counter test and the threads-planned test
- [ ] Requirements: REVIEW-044 corrected, `just requirements-update` run
- [ ] Changelog: one line under `## Unreleased`
- [ ] Local gates at `<sha7>`:
- [ ] Review: approved at `<sha7>`
- [ ] Verified at `<sha7>`
- [ ] CI green at `<sha7>`

</details>
