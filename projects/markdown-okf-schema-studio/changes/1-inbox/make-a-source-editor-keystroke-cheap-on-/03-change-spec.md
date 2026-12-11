# Make a source editor keystroke cheap on large documents

Project rules: the constitution (`.agents/constitution.md`) and `AGENTS.md` of the repository; this
specification does not restate them. Facts and figures come from the accepted study
`performance-analysis` (CR-592), report `04-study-report.md`, finding 2, measured on commit
`c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa` (answer A1).

## Goal

A writer types in the source editor of a large Markdown document and watches the preview follow.
Today each keystroke takes 0.89 s (median, 500 kB document) to 2.98 s (2 MB) to show in the
preview, against a limit of 100 ms for a gesture. The study's host profile of two live keystrokes on
the 2 MB mix shows the host spending its time parsing the whole page with parse5 (tokenizer
1109 ms, source locations 269 ms of 6.7 s sampled) and in the garbage collector (722 ms): the host
builds the page from the render, then parses the finished page again, with source locations, and
serialises it, only to decide whether it may patch the loaded page and to cut out the content
container (`analyze` in `src/core/preview/contentPatch.ts`). With math in the document the page
builder parses and serialises the whole page one more time (`renderMathHtml`).

After this change, the host builds the page and plans the patch without parsing the finished page
again: it keeps what it knows of the page it built, takes the content of the patch from the content
fragment it put there, and decides on the shell without a parse. The writer sees the same preview,
sooner. Nothing else changes (answer A2).

## What changes

The change is in `src/core` and `src/session` only, so it holds for every host: the VS Code
extension and the web host of the embedding change requests (answer A4). It names behaviour and
seams, not line numbers, because CR-594 to CR-597 change the same session and page code first.

### 1. The page builder says where its content is (`src/session/webview.ts`)

- `buildPreviewWebviewHtml` returns, besides the page HTML it returns today, what the planner needs
  of that page: the inner HTML of the content container `<main id="sphinx-myst-preview-content">`
  and its place in the page, and what the planner compares to decide that two pages have the same
  shell. It finds them while it builds the page (from the sanitiser's pass, which already walks the
  whole tree, and from the string splices that follow it), never by parsing the finished page.
- What counts as the shell does not change. It is the page without: the content container's
  children; the content container's `ALIGNED_FLOAT_ATTRIBUTE` (the page sets it again after a
  patch); the status region `aside[data-sphinx-preview-status]`; the text of the runtime scripts
  (`data-sphinx-preview-scroll-sync`, `data-sphinx-preview-runtime-context`); the nonces, normalised
  as `normalizeNonces` does today.
- The content container is the first one in document order, as the tree walk of `analyze` finds it
  today. Text that only looks like its start tag (in an attribute value, a comment, a raw HTML block
  or a code block of the document) never moves the place found.
- `setPreviewStatus` (`src/core/preview/previewStatus.ts`) and the other string edits made after the
  builder (`reuseNonce`) keep that description true, or the planner treats the page as unknown and
  falls back to today's analysis (section 3).

### 2. One parse of the page on the host per render

- `renderMathHtml` (`src/core/render/mathRenderer.ts`) no longer parses and serialises the whole
  page: the typesetting works on the content (in the sanitiser's tree or on the content fragment)
  and its stylesheet goes into the head by a splice, as the builder's other injections do.
- A render shown in the preview parses the page on the host once, in the sanitiser
  (`rewriteSphinxHtml`), whatever the document holds (math, diagrams, frontmatter, comments). The
  sanitiser's extra passes when the resource priming missed a request (`MAX_PRIMING_PASSES`) stay as
  they are: a keystroke does not normally trigger them.
- `injectPlantUmlDiagrams` (JAR engine only, after the render, `src/session/features/plantUml.ts`)
  is not on the keystroke path and keeps its parse; its patch goes through the planner of section 3
  like any other.

### 3. The planner keeps the previous page's analysis (`src/core/preview/contentPatch.ts`)

- `planContentPatch` plans a live render's patch from what the builder gave (section 1) for the new
  page and from what it kept for the loaded page, without parsing either page. The memory of
  analysed shells (`rememberedShells`, at most 3, keyed by a digest, no page text kept) stays the
  way the loaded page is found again after `reuseNonce`.
- The decision is the same as today in every case: a patch exactly when the shells are equal and the
  content is patchable (`contentIsPatchable`: within `MAX_PATCH_CONTENT_LENGTH`, no `nonce=`, no
  `<script`); the content sent is the same string; every condition of `showPreview` in
  `src/session/features/rendering.ts` that loads a new page document instead (SwRS-MDOKFSTUDIO-LIFE-071)
  is unchanged.
- When the planner has no description for a page (a page another path built, a status page, a page
  edited after the builder), it analyses it as today. `extractMainContent` keeps its parse for
  `src/session/features/baselineDiff.ts`.
- The PlantUML deferred patch (`src/session/features/plantUml.ts`) uses the same planner.

### 4. Requirements

- SwRS-MDOKFSTUDIO-LIFE-069, verification notes, internal scenario (a) "The loaded page is not
  parsed again": rewritten to the new behaviour (a live render's patch is planned without parsing
  the new page or the loaded page; the page is parsed once on the host, by the sanitiser), with its
  method and criteria. No scenario visible to the writer changes. SwRS-MDOKFSTUDIO-LIFE-071,
  SwRS-MDOKFSTUDIO-THEME-043, SwRS-MDOKFSTUDIO-TRUST-022 and SwRS-MDOKFSTUDIO-MYST-024 keep their
  text; their markers move with the code that moves.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

### 5. Documentation

- `CHANGELOG.md`, "Unreleased": one line in the file's wording for a performance change, with the
  before and after medians of evidence E5 at 500 kB and 2 MB, naming the pull request, so the
  release notes can give it a highlight with figures.

## Decisions carried (02-answers.md)

- A1, source of facts and figures: the accepted study report of `performance-analysis`. Goal and
  evidence E5.
- A2, no visible behaviour change other than speed and the end of unwanted page reloads: the page
  shown, the patch decision and the content sent are the same (sections 1 to 3, evidence E1 to E3).
  This CR removes no reload on its own; it does not change the 2 s acknowledgement wait (out of
  scope). A change of what the user sees or can do is a question, not a default.
- A3, target and measure: the study's threshold for this journey is 100 ms from the keystroke in the
  source editor to the preview. This item alone cannot reach it: the MyST render of the whole
  document in the render worker, the page's morph (finding 5) and the 40 ms debounce of the render
  queue stay. The figure to improve and its measure are evidence E5, with `just perf-campaign`
  (CR-593). No new blocking threshold in CI.
- A4, runs after CR-594 to CR-597; names behaviour and seams, not line numbers; covers the web host
  as well as VS Code: the change is in `src/core` and `src/session`, used by both hosts (evidence
  E4).
- Owner's approval: P1 item of the performance rework group, with `edit-mode-restyle` and the
  measure of visible blocks, which touch the same code; the Chief of Staff finalises and plans.

## Out of scope

- The full reload after a slow acknowledgement (`CONTENT_PATCH_ACK_TIMEOUT_MS`, finding 1): the CR
  `stop-reloading-a-large-page-in-full-afte`.
- The page's cost of applying a patch (`contentMorph.replace`, comment highlights, finding 5): the CR
  `make-a-page-patch-cost-follow-the-change`. The patch message still carries the whole content.
- Saving a comment (finding 3), the block measures (finding 4), diagram drawing (finding 6), edit
  mode and block open (findings 7 and 8).
- The MyST render itself (`renderPreviewSource`, the render worker): no incremental render.
- The sanitiser's priming passes, the frontmatter analysis per render (PERF-14), the debounce.
- Any measure in the web host: `just perf-campaign` drives VS Code only.

## Evidence

- E1, same page: a unit test builds the page with `buildPreviewWebviewHtml` for each fixture of
  `tests/fixtures/sphinx-features`, for a document with math, one with frontmatter and the 500 kB
  mixed document of the generator CR-593 brings to `test/probe/`, and checks the page HTML equals
  the page the base commit builds, the nonce aside: the SHA-256 of each base page is produced once
  from the base commit and checked in with the test (no page text in the repository). It fails if
  the math, a splice or the status differ.
- E2, same decisions: a unit test in `test/core/preview/contentPatch.test.ts` runs the new planner
  and the analysis-based one (`analyze`, kept for `extractMainContent`) on pairs of pages and checks
  they give the same answer and the same content: equal shells; another shell (math appears, a
  diagram engine appears, frontmatter table on and off, aligned floats); content over
  `MAX_PATCH_CONTENT_LENGTH`; content with `nonce=` or `<script`; a status page; text that looks
  like the content container's start tag in an attribute value, a comment, a raw HTML block and a
  code block; a page after `reuseNonce` and after `setPreviewStatus`. The existing T34, P-03,
  THEME-043, LIFE-071 and aligned-float tests stay green with their assertions unchanged.
- E3, no second parse: a test counts the whole-page parses on the host (a counter readable by tests,
  as `parsedPageCount` is today) and checks that a live render shown through `updatePreview`, then a
  second one patched over it, parse the page once each (the sanitiser), with math in the document
  and without; and that the planner parses no page for them. It fails on the base commit (today: the
  sanitiser, the math pass and `analyze`).
- E4, both hosts: the session test of E3 runs with the in-memory host (`src/host-memory`), host
  neutral; the web host's typing tests of CR-596 stay green; `test/page/runtimeContentPatch.test.ts`
  and `test/page/contentPatchInChromium.test.ts` stay green.
- E5, the figure: `just perf-campaign` (CR-593), journey "keystroke in source editor to preview", on
  the 500 kB and 2 MB mixed documents, 3 launches, run at the base commit (before) and at the head
  (after), on the same machine at rest (load under 20 % before each launch, as the study did). The
  pull request gives both medians and p95 with sample counts. Accepted when the after median is
  lower than the before median on both documents. If the campaign offers its CPU profile option,
  one 2 MB profile after the change shows parse5 no longer among the host's hottest functions, and
  the pull request says how the remaining time splits (worker render, host page build, page).
- E6, gates: `just check`, `just requirements-lint`, and `just preflight` (Windows: its static and
  security stages; CI runs the rest).

## Questions for the Chief of Staff

1. Acceptance of E5: is "after lower than before on both documents" enough, or must the change
   reach a minimum gain (for example the host's share of the keystroke halved at 2 MB)?
2. Order with `make-a-page-patch-cost-follow-the-change` (finding 5): both change what the planner
   sends (this CR keeps the whole content; finding 5 sends only the changed blocks). Should this CR
   go first, so finding 5 builds on the builder's description of the content, or the other way round,
   in one stack?
3. E5 needs `just perf-campaign`, which CR-593 (active) brings. Confirm this CR depends on CR-593 as
   well as on CR-594 to CR-597.
