## Summary

Typing in the source editor of a large Markdown document is slow to show in the preview: a keystroke takes about 0.89 s (500 kB document) to 2.98 s (2 MB) against a 100 ms target for a gesture. A profile of the host shows it spending its time parsing the whole page with parse5 several times: it builds the page, then parses the finished page again to decide whether the loaded page can be patched and to cut out the content, and parses and serialises it once more when the document has math.

This change builds the page and plans the patch without parsing the finished page again. The writer sees the same preview, sooner. This alone does not reach the 100 ms target: the document render in the render worker, the page's own patch cost and the render debounce stay.

## Deliverables

- The page builder returns, besides the page, a description of it: where the content container's content is and a key of the page's shell. It gets them while it builds the page, by serialising the shell and the content apart, never by parsing the finished page.
- The patch planner takes the content and the shell key from those descriptions and decides exactly as before (a patch when the shells are equal and the content is patchable). A page with no description (a status page, a page built by another path) is analysed as before.
- Math is typeset in the sanitiser's tree and its stylesheet is spliced into the head; the page is no longer parsed and serialised a second time.
- Status changes, nonce reuse and the frontmatter refresh of the recorded page keep the description true, so the next keystroke does not fall back to the analysis.

```mermaid
flowchart LR
  R[Render] --> S[Sanitiser: one parse]
  S --> B[Page builder: shell + content apart]
  B --> D[Page description]
  D --> P[Planner: no parse]
  P --> M[Patch message]
```

**UNVERIFIED:** the figures (E5) and the page equality with the previous builder (E1) are not measured yet.

## Changes

- `src/core/security/html-sanitizer.ts`: serialises the shell and the content container's content apart; counts its parse.
- `src/session/webview.ts`: builds on the shell and returns the page description.
- `src/core/preview/pageDescription.ts` (new): the description, its shell key and the edits that keep it true.
- `src/core/preview/contentPatch.ts`: plans from descriptions, falls back to the analysis.
- `src/core/render/mathRenderer.ts`: typesets in the tree; head stylesheet by a splice.
- `src/core/preview/previewStatus.ts`, `src/core/frontmatter/propertiesTable.ts`, `src/session/features/*`: keep the description true or drop it.
- `src/core/preview/pageParseCounter.ts` (new): counter of whole-page parses, readable by tests.

## Impacts

No visual change: the page shown, the patch decision and the content sent are the same. Developers: `buildPreviewWebviewHtml` returns a page description; `renderMathHtml` is split into a tree function and a head-assets function.

## Blast radius

Grade: 2. The page builder and the patch planner are shared by every host, so a wrong shell key could patch where a reload is needed (or the reverse). A description is used only when it describes exactly the recorded page, otherwise the previous analysis runs. Rollback is a `git revert`.

## Test plan

- [ ] New or changed tests (they fail on the previous code): planner against the analysis on pairs of pages, and a session test counting parses with the in-memory host.
- [ ] Requirements: SwRS-MDOKFSTUDIO-LIFE-069 rewritten, markers moved, `just requirements-update`.
- [ ] Changelog: one line under `## Unreleased` (figures to fill in once measured).
- [ ] Local gates at `e3fcc3c`: `just check` pass (at the previous head `bccc889` a first run failed one unrelated screenshot test of the requirements viewer; the rerun passed)
- [ ] Review
- [ ] CI green

## Autonomous decisions

- A description is used only when it describes exactly the recorded page text; any other page is analysed as before. This makes a missed edit site slow, never wrong.

## Known gaps

- **UNVERIFIED:** the keystroke figures (before and after) are not measured yet.
- **UNVERIFIED:** the page built is byte-identical to the previous one on the fixtures; this is not compared yet.
- With the JAR PlantUML engine, a page with diagrams has no description, so each keystroke still parses the new page once through the fallback; this engine's own parses stay.
- The math head assets are built by hand to match the previous parser output; the equality check must confirm it (**UNVERIFIED** above).
- The remaining parses (sanitiser priming passes, frontmatter, JAR engine, baseline diff) stay on purpose.

<details>
<summary>Details</summary>

## Human decisions

- The study's threshold (100 ms) is a target this change alone does not reach; the figure to improve is the keystroke median measured by the performance campaign.

</details>

## Internal references

CR-601, batch-14.
