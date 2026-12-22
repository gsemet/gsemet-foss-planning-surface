## Summary

An edit made after a comment is created or deleted must write at the right line. The page renumbers the blocks below a changed comment thread and keeps a record of each block's source lines; if that record went stale, a later edit that brings a block back to its former lines would leave a wrong `data-line` and write at the wrong place. This pull request looks for that defect in the Studio itself (a real VS Code window), on both ways the host sends an edit (a delta, or the whole content), for a created and a deleted comment, with edit mode off and on.

No defect was found, so `src/` does not change. The pull request pins the behaviour with tests, so the Studio is checked and not only the web host.

## Deliverables

- A test that plays the sequences in a real VS Code window and compares every element's line, block and tab attributes (and, in edit mode, the blank-line blocks and insertion bars) with a preview opened on the same text. It records which way the host sent the edit and checks that no comment change fell back to a document load.
- Two Chromium cases in the default CI: an edit sent as the whole content after a comment, and an edit after a comment deleted in place.
- The second row of scenario S16 of `SwRS-MDOKFSTUDIO-WORK-015` now names the whole content, a deletion and edit mode.

Sequences run in the real window, each compared with a preview opened on the same text, and the way the host sent the edit:

| Sequence | Path |
| --- | --- |
| 1. Comment created, then an edit that brings the blocks below back to their former lines | delta |
| 2. The same, with an edit of the first and the last chunk | whole content |
| 3. Comment deleted, then an edit that brings the blocks back | whole content |
| 4a. Sequence 1 with edit mode on, blank lines and an insertion bar below the comment | delta |
| 4b, 4c. Sequences 2 and 3 with edit mode on | whole content |

Why the record cannot go stale: `followThreadChange` keeps the records with the page after each in-place comment change, on both patch paths. After the page renumbers the blocks, the record follows, so the record and the page agree before the next patch. The tests fail when that renumbering is skipped (two deliberate defects, kept out of the commit).

## Blast radius

Grade: 1. Tests and requirement text only; a `git revert` restores the previous state.

## Autonomous decisions

- The deletion case in Chromium uses a plain paragraph after the commented passage: a deletion is taken in place only for a passage inside a line followed by a plain paragraph. A start marker at line start, or a code fence after the thread, makes the host send a delta instead, and the existing "created and deleted" case takes that route.
- The whole-content path is reached by editing the first and the last chunk of the document after reverting the comment.

The new integration test runs in the heavy CI jobs only; it passed there at `ac904d2` and in a local real window.

<details>
<summary>Details</summary>

## Changes

- `test/integration/staleRecordAfterThreadChange.test.ts` (new), registered in `test/integration/trusted-suite.ts`, `test/shared/trustedParts.ts` and `test/shared/e2eGroups.ts` (group `review-annotations`), with the two count tests that follow.
- `test/host-web/commentThenEditInChromium.test.ts`: the path can be pinned to `full`, two cases added, and the comparison with a loaded Studio reads both sides again on each attempt (the thread marks are decorated after a load).
- `requirements/tiers/swrs/workspace/SwRS-MDOKFSTUDIO-WORK-015.md` (S16, verification notes) and `requirements/tiers/log.md`.

## Impacts

No visual change, no change for users.

## Test plan

- [x] New or changed tests (they fail on the previous code): the new tests are red with a defect in the renumbering of the records
- [x] Local gates at `ac904d2`: the Chromium case file passes 10 runs in a row, both `editEqualityInChromium` files pass, `just requirements-lint` passes, and the integration test passes in a local real window; `just check` passes in the CI jobs `static` and `static-windows`. The PR's CI is the pre-push gate.
- [x] Evidence: reproduction record, deliberate-defect outputs and green runs, kept by the maintainers outside the pull request
- [x] Review: approved at `e4516b2` (committed as `ac904d2`)
- [x] Verified at `ac904d2`
- [x] CI green at `ac904d2`: the PR's jobs and the heavy run (integration included) pass

</details>

## Internal references

CR-654, batch 16.
