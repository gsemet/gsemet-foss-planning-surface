## Summary

A long document is patched in place when its source changes: only the changed blocks are sent, and the blocks below them are kept and renumbered. In a list that mixes checkboxes and radio options, the radio group lists its options in `aria-owns`, and each option has an id made from its line (`myst-radio-<line>`). Two things went stale after lines were added or removed above the list, so a screen reader could be told to read elements that no longer exist, or the wrong option:

- the renumbering of a kept block skipped `aria-owns`;
- the key the page records for a kept block was not renumbered, so a later patch that carried the block with its former ids matched the old key, kept the block, and left its ids and `aria-owns` at the wrong lines. Radio-only lists and tabs (`myst-tab-<line>-<n>`) were hit too.

After any sequence of content patches, the ids and `aria-owns` now equal those of a page loaded fresh with the same text.

## Deliverables

- `aria-owns` is renumbered with the other identifier attributes, from the one shared list the comment renumbering already uses.
- When the page renumbers a kept block, it also renumbers the text its key was made from (the host's HTML, never the live block) and hashes it again. A later patch that carries the block at its new lines keeps the node; one that carries it at other lines rebuilds it.

```mermaid
sequenceDiagram
    participant Host
    participant Page
    Host->>Page: delta, suffixLineDelta +1 (group kept)
    Page->>Page: ids and aria-owns +1, key recomputed from the renumbered host text
    Host->>Page: patch carries the group at its new lines
    Page->>Page: same key, node kept
    Host->>Page: patch carries the group at its former lines
    Page->>Page: different key, block rebuilt, ids right
```

- The Chromium test file `contentPatchDeltaInChromium` now runs in CI (the `visual` job, through `test:breakout`), with its existing tests.
- The edit equality cases that were marked as known divergences because of this defect are ordinary tests again.

## Changes

- `src/page/modules/contentMorph.ts`: `aria-owns` in the renumbering, and a recorded source text, kept only for blocks that hold tab or radio identifiers, renumbered and re-hashed on a shift.
- `src/core/render/attributeShift.ts`: the identifier-list renumbering is exported (`shiftIdentifierList`) so the page and the key use the same rule.
- Tests: unit tests of both paths and of the key; two sequences in a rendered long document; the edit equality to-dos removed; the test file added to `test:breakout` and to the workflow test that lists it (the suite gains a file).
- The requirement on radio groups gains a scenario for the identifiers of a patched radio group, with its markers.

## Impacts

No visual change: only the identifiers and `aria-owns` that assistive technology reads are corrected.

## Blast radius

Grade: 1. Local to the in-place patching of the preview page; a plain `git revert` restores the previous behaviour. A block without such identifiers keeps its key and costs nothing more.

## Test plan

- [x] New or changed tests (they fail on the previous code): unit tests of both paths and of the key, and two sequences in a rendered long document; on the previous code the first patch already fails, and with only the `aria-owns` renumbering the second patch of the second sequence fails (verified at 17f83ec)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`: scenario S4 added to `SwRS-MDOKFSTUDIO-MDEXT-005`, `just requirements-lint` green
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: unit tests of the page module (23), the rendered-page tests of the file (9), the edit equality run (332 pass, 24 to-dos left, none of them radio ones); the long local gate was not run, CI covers it
- [x] Review: approved at 2a58100, committed as 17f83ec (the commit adds only the changelog reference)
- [x] CI green: every non-skipped check passes at 17f83ec, the `visual` job runs the new Chromium tests (5m40s before, 5m24s after, limit 15m)

## Autonomous decisions

- The recorded source text is kept per block only when it may hold a line identifier, to keep memory flat on large documents.

## Known gaps

- A comment change (`applyThreadChange`) still does not tell the page's records; this change covers sequences of content patches without a comment change between them, and a separate follow-up will cover the other.
