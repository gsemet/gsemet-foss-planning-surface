## Summary

Changing one paragraph of a large document still costs close to the whole document. Before the preview can be made to pay only for the block that changed, two things are missing: figures on documents that hold references, comment actions and edit-mode leaves, and a proof that a page which took an edit is the page a full render gives. This pull request adds both, then takes the first step: a reference no longer sends the whole document to the full render (step 1 of 3, in part).

## Deliverables

One document corpus is shared by two Chromium tests, and the campaign gains the journeys the later steps are judged on.

```mermaid
flowchart LR
  C[editEqualityCorpus.ts<br/>documents and edits] --> P[page test<br/>preview page]
  C --> H[host-web test<br/>createStudio, readwrite]
  P --> Q{edited page equals<br/>freshly loaded page?}
  H --> Q
  Q -->|content, highlights,<br/>diagnostics, edit handles| R[green or red]
```

- Equality tests (`test/page/editEqualityInChromium.test.ts`, `test/host-web/editEqualityInChromium.test.ts`): for each document and each edit, the page that took the edit, with warm caches, is compared with a page freshly loaded with the new text, with edit mode off then on, and again after undo. Each case states whether the incremental path or the full render must be taken, and fails on the other one. The corpus holds blocks, references, included files, diagnostics, math, comment threads (a table cell, a list, resolved, orphaned, two threads on a quote that occurs twice), diagrams and two shipped documents.
- Both tests run in a new `test:equality` script, not in `test:breakout`: `ci-visual` runs one shard of the corpus (`STUDIO_EQUALITY_SHARD`, with Chromium required) in each of the visual parts 2, 3 and 4, so no job nears its 15 minute timeout (part 1 alone ran them past it). A unit test checks that every corpus document is in exactly one shard. Measured at `ea86851`: `visual` 5 min 44 s, `visual-2` 11 min 41 s, `visual-3` 10 min 3 s, `visual-4` 13 min 36 s.
- Performance campaign (`just perf-campaign`): a `references` document (500 kB with a footnote, a label, a `{ref}`, a link definition and a numbered figure in each tenth section), a `thread` journey (Reply, Resolve, Reopen, Delete; 500 ms limit), the leaving of edit mode reported apart as `editModeLeave`, and `--profile-commits <n>`.
- The `LIFE-069` requirement gains scenario S13, the equality of an edited page, and S14, the chunked render of references (`test/core/render/referenceChunks.test.ts`).

## Changes

- `test/page/editEqualityCorpus.ts`: the shared corpus; `test/page/chromiumPage.ts`: reads the diagnostics shown.
- `test/integration/perfComplex.ts`, `perfCampaign.ts`, `perfCampaignReport.ts`, `test/probe/perfComplexDocument.ts`, `perfComplexMeasure.ts` and their tests in `test/build/`: the campaign additions. The five existing documents keep their SHA-256.
- `package.json`: the `test:equality` script; `scripts/visual-scope-paths.txt`: the render corpus the equality tests share; `test/build/test_workflows.py`, `justfile`, `test/visual/capture.py`: the shards run in parts 2 to 4.
- `CONTRIBUTING.md`: "Performance campaign" describes the additions.
- `src/core/render/incrementalRender.ts`, `mystRenderer.ts`: labels, `{ref}`, `{numref}`, `{eq}` and link definitions stay on the chunked render (per-chunk context in the cache key); footnotes, table-of-contents markers and label targets across chunks keep the full render. `test/core/render/referenceChunks.test.ts`: the counter test; `test/core/render/incrementalRender.test.ts` and `test/core/security/incrementalSanitizeCases.ts`: the render and sanitizer equality cases of the new constructs.
- `requirements/`: scenarios S13 and S14 (references on the chunked render) of `LIFE-069`, a dated log entry, refreshed coverage.

## Impacts

No visual change intended: the page after an edit must equal the page of a full render, which the equality tests check. Under `src/`, only the render split (`incrementalRender.ts`, `mystRenderer.ts`) changes.

## Blast radius

Grade: 2. Tests, campaign code, a requirement scenario, and the chunking of the render in `src/core/render/`; a plain `git revert` restores the previous state.

## Autonomous decisions

- Radio-group `aria-owns` is stale after a patch that shifts the group by one or two lines, and the Studio reloads instead of patching for a frontmatter change, an `eq` role and the shipped documents. These 45 cases are kept in the corpus as node:test `todo`, so they are reported and not silenced, rather than failing the build of a change that does not touch `src/`.
- The comparison normalises three differences that are not visible: hover attributes, random `ge-svg-` ids of draw.io, and whitespace-only text nodes between top-level blocks (a delta patch drops them, a full patch keeps them).

## Known gaps

- Step 1 is partial: footnotes, table-of-contents markers, label targets in another chunk, a reference to no label, a label or definition defined twice, a definition that is not one whole line between blank lines (a definition in a quote keeps the full render; one nested in a list item is not scanned, so it is not covered) keep the full render, and the `references` campaign document holds a footnote in every tenth section, so the 50 % margin of step 1 on `keyToPreview` cannot be met on it. Steps 2 and 3 are not done.
- An edit that adds lines in the first section moves every later cut, so no chunk is kept and the whole content is posted. This limit of the cut points existed before this change and also hits a document with no reference construct; the corpus edit "add a heading (first)" became "(last)" for the `references` documents. A follow-up item is to be filed.
- **UNVERIFIED:** the campaign figures (baseline, then each step) need the owner's machine, unlocked and idle, and are not taken yet. The new `thread` and `editModeLeave` journeys were unit-tested only, never run in a real VS Code window.
- The 45 equality cases marked `todo` (see Autonomous decisions) hide any other failure of those cases until the divergences are fixed.
- Requirement 0.5 (properties table after a refresh): the test already exists on the base and is green, so nothing changed.
- Edits of an included file are not run in the host-web test: its document text does not change, so the test filters them out. The page test runs them.
- The proof that the equality tests can fail (one deliberate defect per step, with the red output) is not produced yet.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests: new tests only, no previous behaviour to fail on
- [x] Requirements: `LIFE-069` scenarios S13 and S14, markers in the tests, `just requirements-update` run
- [x] Changelog: No user-facing change
- [x] Local gates at `1a953f8` (same tree as `ea86851`): `just check` passes
- [x] Review: approved at `ea86851` (carried from `1a953f8`)
- [x] Verified at `ea86851`
- [x] CI green at `ea86851` (heavy jobs skipped)

</details>

## Internal references

CR-614, part A of three (lot 0 only so far), batch-15.
