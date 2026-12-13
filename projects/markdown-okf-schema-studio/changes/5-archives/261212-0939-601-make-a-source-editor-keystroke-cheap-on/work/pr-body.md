## Summary

Typing in the source editor of a large Markdown document is slow to show in the preview. A profile of the host showed it parsing the whole page with parse5 several times per keystroke: it built the page, then parsed the finished page again to decide whether the loaded page could be patched and to cut out the content, and parsed and serialised it once more when the document has math.

This change builds the page and plans the patch without parsing the finished page again. In the performance campaign (real VS Code windows, built-in PlantUML engine, 24 samples each) the median keystroke goes from 874.6 ms to 799.8 ms on a 500 kB document, from 2791.7 ms to 2572.3 ms on 2 MB, and from 1125.3 ms to 970.7 ms on 500 kB with math. The writer sees the same preview, sooner. This alone does not reach the 100 ms target for a gesture: the document render in the render worker, the page's own patch cost and the render debounce stay.

## Deliverables

- The page builder returns, besides the page, a description of it: where the content container's content is and a key of the page's shell. It gets them while it builds the page, by serialising the shell and the content apart, never by parsing the finished page.
- The patch planner takes the content and the shell key from those descriptions and decides exactly as before (a patch when the shells are equal and the content is patchable). A page with no description (a status page, a page built by another path) is analysed as before.
- Math is typeset in the sanitiser's tree and its stylesheet is spliced into the head; the page is no longer parsed and serialised a second time.
- Status changes, nonce reuse and the frontmatter refresh of the recorded page keep the description true, so the next keystroke does not fall back to the analysis, including on pages with a diagram engine script.

```mermaid
flowchart LR
  R[Render] --> S[Sanitiser: one parse]
  S --> B[Page builder: shell + content apart]
  B --> D[Page description]
  D --> P[Planner: no parse]
  P --> M[Patch message]
```

| Median keystroke to preview | Before | After | p95 before | p95 after |
|---|---|---|---|---|
| 500 kB mixed document | 874.6 ms | 799.8 ms | 1007.6 ms | 838.8 ms |
| 2 MB mixed document | 2791.7 ms | 2572.3 ms | 2888.6 ms | 2842.2 ms |
| 500 kB with math | 1125.3 ms | 970.7 ms | 1230.0 ms | 1050.3 ms |

Measured with `just perf-campaign`'s journey "live" (3 launches, 24 samples per document), before at `dd67399` (the base) and after at `6d6a8df`, on the same machine under a low load.

No screenshot: the preview is the same. Pages built before and after are byte-equal for the mixed documents; pages with math differ only by empty attributes written bare instead of `=""` (parsed, the two pages are equal).

## Changes

- `src/core/security/html-sanitizer.ts`: serialises the shell and the content container's content apart; counts its parse.
- `src/session/webview.ts`: builds on the shell and returns the page description.
- `src/core/preview/pageDescription.ts` (new): the description, its shell key and the edits that keep it true.
- `src/core/preview/contentPatch.ts`: plans from descriptions, falls back to the analysis.
- `src/core/render/mathRenderer.ts`: typesets in the tree; head stylesheet by a splice.
- `src/core/preview/previewStatus.ts`, `src/core/frontmatter/propertiesTable.ts`, `src/session/features/*`: keep the description true or drop it.
- `src/core/preview/pageParseCounter.ts` (new): counter of whole-page parses, readable by tests.
- `scripts/visual-scope-paths.txt`: lists the test helper of the math renderer.
- Tests: `test/core/preview/contentPatch.test.ts`, `test/host/lifeReq.requirements.test.ts`, `test/core/render/mathRenderer.test.ts`.

## Impacts

No visual change: the page shown, the patch decision and the content sent are the same. Developers: `buildPreviewWebviewHtml` returns a page description; `renderMathHtml` is split into a tree function and a head-assets function.

## Blast radius

Grade: 2. The page builder and the patch planner are shared by every host, so a wrong shell key could patch where a reload is needed (or the reverse). A description is used only when it describes exactly the recorded page, otherwise the previous analysis runs. Rollback is a `git revert`.

## Autonomous decisions

- A description is used only when it describes exactly the recorded page text; any other page is analysed as before. This makes a missed edit site slow, never wrong.

## Known gaps

- The frontmatter refresh still parses the whole recorded page about three times per render cycle (about 29 % of the host's profiled time at 2 MB), so parse5 stays among the host's hottest functions. It is out of scope here.
- With the JAR PlantUML engine, a page with diagrams has no description, so each keystroke still parses the new page once through the fallback; this engine's own parses stay.
- A page with math differs from the previous page by empty attributes written bare instead of `=""`; parsed, the two pages are equal. The math head assets are built by hand.
- The remaining parses (sanitiser priming passes, JAR engine, baseline diff) stay on purpose.

<details>
<summary>Details</summary>

## Human decisions

- The study's threshold (100 ms) is a target this change alone does not reach; the figure to improve is the keystroke median measured by the performance campaign.

## Test plan

- [x] New or changed tests (they fail on the previous code): planner against the analysis on pairs of pages, and session tests counting parses with the in-memory host, including a document with a diagram engine script on the second and third keystroke.
- [x] Requirements: SwRS-MDOKFSTUDIO-LIFE-069 rewritten, markers moved, `just requirements-update`.
- [x] Changelog: one line under `## Unreleased`, with `#693` and the 500 kB and 2 MB medians.
- [x] Local gates at `8b9e5f7`: `just check` pass.
- [x] Review: approved at `e3fcc3c` plus the round 3 diff, committed as `6d6a8df`; the changelog commit `8b9e5f7` approved after it
- [x] Verified at `6d6a8df`; the one commit above it only changes `CHANGELOG.md`
- [x] CI green at `8b9e5f7` (pull request checks) and at `6d6a8df` (pull request checks and the heavy run; one unrelated real-window test, open-at-line, was re-run once after a timeout)

</details>

## Internal references

CR-601, batch-14.
