## Summary

On a large document the preview measured the position of every block that has a source line, all at once, each time the layout might have changed: at opening, after an edit, a comment, an image load or a resize. The performance study of the preview found this measure at the head of the CPU profiles of opening and editing a 2 MB document (`getBoundingClientRect`, `querySelectorAll`, the mapping parse and `getClientRects`).

The preview now measures only the blocks near what the reader sees (the viewport plus a margin, and the nearest visible block above and below), and measures the others when the page goes to them. Nothing else changes for the user: the same scroll positions, the same scroll sync with the text editor, the same anchor kept through updates, the same line marker and navigation.

## Deliverables

- A new module `src/page/features/blockLayout.ts` holds the list of mapped blocks (read from attributes only, rebuilt when the content changes, not when the layout changes), the measured zone and its cache.
- `installScrollCore` uses it: the geometry reads of one measure, and of one layout check, no longer grow with the block count.

```mermaid
flowchart LR
  content[content change] --> list[list of mapped blocks<br/>attributes only]
  layout[layout change / scroll / jump] --> zone[measured zone<br/>viewport + margin + 2 neighbours]
  list --> zone
  zone --> map[anchor map]
  map --> readers[reading line, scroll sync,<br/>pin, navigation, line marker]
```

| Page of N mapped blocks | Before | After |
| --- | --- | --- |
| Blocks whose rectangle is read at opening | N | the zone, its two neighbours and a bounded search (22 at 2732 and at 5332 blocks, in Chromium) |

## Changes

- `blockLayout.ts`: the list of mapped blocks (path normalized once per rebuild), a binary search in DOM order for the zone, the nearest visible block above and below, a hidden run skipped by ancestor, the measured entries as a cache.
- `scrollCore.ts`: `parseMappings` is gone; the reading line, the jumps (source scroll, navigation, pin, restored state, reveal), the line marker lookups and the settling pass make sure the zone they need is measured first. A pending scroll still sees a height change below the zone, through one read of the content height.
- `shownContent.ts`: its one observer also reports a change of a mapping attribute, so no second observer is added.
- `buildConstants.ts`, `scripts/page-bundle.mjs`: the zone margin is a named constant (one viewport on each side) that the unit-test bundle can widen.
- Requirements (the page keeps one reading anchor, scenario "A long page measures the blocks near the viewport"), the scroll anchoring document and the glossary name the measured zone.

## Impacts

No visual change. Only speed: opening and editing a large document read the geometry of far fewer blocks.

## Blast radius

Grade: 2. The scroll core is shared by scroll sync, the line marker, navigation and comment placement. A wrong zone would show as a wrong line at the reading line; a plain revert restores the full measure.

## Test plan

- [x] New or changed tests (they fail on the previous code): `runtimeBlockLayout.test.ts`, the Chromium tests `longPageInChromium.test.ts` (page and web host), verified at 5951d7e (6 of 11 unit tests fail on the previous code), carried to 67cd743 (changelog line only)
- [x] Requirements: SwRS-MDOKFSTUDIO-LIFE-119 updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one performance line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at 5951d7e: `just check` pass; `just requirements-update` leaves no diff; Chromium page and web host tests (17 of 17) pass
- [x] Review: approved (round 1 at 5951d7e; round 2, the changelog line, approved at 5951d7e and committed as 67cd743)
- [x] CI green at 67cd743; heavy run (real VS Code groups) green at 5951d7e

## Known gaps

- **UNVERIFIED:** the before and after timings of opening, block open, edit-mode toggle and commit on the 500 kB and 2 MB documents (`just perf-campaign`) were not measured, so the changelog line gives no figure and whether opening a 2 MB document now reaches its 2000 ms threshold is not known.
- The real VS Code groups of scroll sync ran at the first pushed head (5951d7e) in the heavy run https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/48994634291; the head of this PR differs only by the changelog line.
- The sticky heading band still reads every heading's rectangle; it is out of scope here.
- The web host test checks the reading line and the anchor through `createStudio`, but not a reported line or a comparison with a whole-zone page: the web host posts no scroll message, and the whole-zone comparison runs in the page tests only.
- The zone search assumes that the blocks' tops follow DOM order (true for flow, floats, flex and grid rows); a page layout that breaks it (multi-column, `order`, positioned blocks) could place the zone wrongly. The long-page tests cover a card grid and a float.
- A height change outside the measured zone is seen by a pending scroll only through the content height (before, every block was read); a change that leaves the content height the same is seen at the next measure of that part of the page.
- A long run of blocks that are only `visibility: hidden` or of zero height, with no hidden ancestor, is still skipped one block at a time, so its reads grow with that run.

## Internal references

- Change request CR-603, batch batch-14, after CR-602.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
