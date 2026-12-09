# Bound recursion and data expansion in SVG, charts and context tags

## Goal

A Markdown document, or a chart data file next to it, must not be able to hang or crash the
preview through deep nesting, self-references or data that expands itself. This CR covers five
MEDIUM findings of the cyber-analysis scanner report
(`2-backlog/P2/cyber-analysis/report.md`):

| Finding | CWE | Where | What a crafted input does today |
| --- | --- | --- | --- |
| `27c13972` | 674 | `src/core/security/svgSanitizer.ts`, `sanitizeSvg` | an `svg` block nested about 2,000 `<g>` deep throws `RangeError` and the whole document fails to render |
| `3cd47c3d` | 776 | `src/core/render/chartInline.ts`, `inlineChartFiles` | an 85-byte JSON data file that names itself re-inlines itself at every level (about 4^21 parses): the page hangs |
| `806a4db8` | 400 | `src/core/render/chartData.ts`, `chartDataUrls` | a self-referencing spec is walked by every path to depth 64: the extension host hangs |
| `f16d9587` | 776 | `src/core/render/chartData.ts`, `parseChartSource` | a 3-line YAML spec with an alias inside its own anchor (`a: &a {b: *a, c: *a}`) is accepted as a chart, which feeds the two walkers above |
| `b27fc994` | 674 | `src/core/render/mystContextTags.ts`, `splitGroupedContextTagHtml` | nested context tags in one blank-line-free block are re-parsed once per level: quadratic time, then `RangeError` |

The owner's rules (`cyber-analysis/01-request.md`, `01-intent.md` of this CR, 2026-12-09):

- A fix that has strictly no impact on behaviour, on the user's cases or on performance is made
  without a grill.
- A guard (a depth or size limit) that could change what a real document shows needs the owner to
  choose the limit. That choice goes to the grill and does not block the other findings.

"No impact on behaviour" is read here as follows: every document that renders today renders to the
same page after the change, byte for byte. A document that hangs or crashes today renders, or shows
a message in place of the one chart at fault. The owner accepted three exceptions to this rule in
the grill (`02-answers.md`, cyber-medium-4-Q3 to Q5); each is named where it applies, and together
under "Owner-accepted changes" below.

## The defects, reproduced

The spec-writer reproduced all five on 2026-12-09 at `main` 970f3d09. The modules were bundled with
esbuild and run with Node 24:

1. `parseChartSource("a: &a\n  b: *a\n  c: *a\n")` returns `ok: true`, and the parsed `spec.a.b`
   is `spec.a` itself (a cycle).
2. `chartDataUrls` on that spec does not return within 10 s (killed by `timeout`).
3. `inlineChartFiles({ data: { url: "a.json" } }, { files: { "a.json": '{"data":[{"url":"a.json"},{"url":"a.json"},{"url":"a.json"},{"url":"a.json"}]}' } })`
   does not return within 10 s.
4. `sanitizeSvg("<svg>" + "<g>".repeat(n) + "</g>".repeat(n) + "</svg>", "p-")` returns at
   n = 1,000 and throws `RangeError: Maximum call stack size exceeded` at n = 2,000.
5. `repairGroupedContextTagHtml` on `"<x>\n".repeat(d) + "body\n" + "</x>\n".repeat(d)`, parsed
   with the renderer's engine, takes 8 ms at d = 10, 833 ms at d = 1,000 and 2,970 ms at d = 2,000.
   At d = 4,000 it throws `RangeError` after 7.5 s.

Two more facts, both checked in the code, set the bounds used below:

- **Today's cut at 256 levels.** The page sanitizer (`walkChildren` in
  `src/core/security/html-sanitizer.ts`) already cuts content nested deeper than
  `MAX_SANITIZER_DEPTH = 256` and leaves the marker "[Content cut: nesting is too deep for the
  preview.]" (SwRS-MDOKFSTUDIO-TRUST-036). Every preview page goes through it: `rewriteSphinxHtml`
  in `src/session/webview.ts`. The HTML export is built from the page's own content
  (`src/session/features/htmlExport.ts`), so it is cut at the same depth. Nothing deeper than 256
  levels is visible today.
- **What a thrown error does.** A `RangeError` thrown in a render pass becomes a `RenderError` for
  the whole document (`src/core/render/renderPipeline.ts`, around line 362). A chart whose spec
  fails `parseChartSource` shows its message with the Chart source section
  (`src/page/modules/vegaView.ts`, line 30, and SwRS-MDOKFSTUDIO-DIAG-121 S4). The host reads no
  data file for it (`src/core/render/diagramKindSteps.ts`, line 68).

## Classification (cyber-fix-Q3)

| Finding | Class | Why |
| --- | --- | --- |
| `f16d9587` | owner-accepted change (cyber-medium-4-Q5) | A Vega or Vega-Lite spec is a JSON tree, so a cyclic spec never drew a correct chart. A spec with several aliases into its own anchor hangs today. A spec with a single loop (`a: &a {b: *a}`) may not hang today: it is walked along one path to depth 64. The owner chose to refuse every self-referencing spec with the new message, so for the single-loop case the message the figure shows changes (see "Owner-accepted changes"). The added check is one linear walk of an object already parsed. |
| `806a4db8` | without compromise | An on-path guard changes nothing for an acyclic spec, which is every spec once `f16d9587` is fixed. |
| `3cd47c3d` | owner-accepted change (cyber-medium-4-Q3) | The rows of a data file are data. Vega never reads a `url` inside them. The one edge this changes is described in "Data stays data". |
| `27c13972` | without compromise | The cap is placed below the 256-level cut that already hides the content. Nothing visible changes, the warnings included. |
| `b27fc994` | 256 levels kept (cyber-medium-4-Q2); owner-accepted change below level 256 (cyber-medium-4-Q4) | A bound of 256 split levels removes the crash, and the page shows nothing deeper than 256 levels anyway (TRUST-036). The worst case is about 257 parses of the block (1.9 s for a 200 KB block, measured); the owner kept 256 after the cost of a lower bound was explained. Below level 256 the block is no longer parsed as Markdown, which the page does not show but which other features read (see "What stops counting below level 256"). |

## What changes

### `src/core/render/chartData.ts`

**`parseChartSource`: refuse a self-referencing spec (`f16d9587`).** After `parse(source)` and the
existing object check, walk the value. The walk uses an explicit stack (no recursion, so a deep
spec adds no new stack failure). It keeps the set of containers on the current path and a
`WeakSet` of containers already finished, so a shared alias (a DAG) is walked once. When a
container is met again while it is still on the path, return:

```ts
{ ok: false, error: "A chart specification cannot contain itself: a YAML alias points back into its own anchor." }
```

- Every self-referencing spec is refused, a single loop included (`a: &a {b: *a}`), not only the
  ones that hang today (cyber-medium-4-Q5).
- Plain anchors and aliases that do not loop (a shared style block, for example) stay accepted,
  and their values are unchanged.
- The `yaml` options are not changed. `maxAliasCount: 0` would refuse every alias, and that is a
  behaviour change.
- The JSDoc of `parseChartSource` says that a self-referencing spec is refused.

**`chartDataUrls`: no walk through a cycle (`806a4db8`).** Keep `depth > 64` and the order of the
URLs. Add a guard on the current path: a container already on the path is skipped. Do not use a
global visited set: an object reached again by a shorter path could then be cut at a different
depth. For an acyclic spec the result is identical to today.

Add `// @implements_req SwRS-MDOKFSTUDIO-DIAG-121` on `parseChartSource`. Add
`// @implements_req SwRS-MDOKFSTUDIO-DIAG-122` on `chartDataUrls` if it has none.

### `src/core/render/chartInline.ts`: `inlineChartFiles` (`3cd47c3d`)

**Data stays data.** The `values` that `inline()` puts into an entry come from a file. `visit` does
not walk into them. Record each object `inline()` filled in a `WeakSet`, and have `visit` skip the
key `values` of a recorded entry. The `values` an author writes in the spec are still walked, as
today. `visit` also gets the same on-path guard as `chartDataUrls`. Keep the `// @implements_req
SwRS-MDOKFSTUDIO-DIAG-122` marker.

This changes one edge, and only one, which the owner accepted (cyber-medium-4-Q3): a data file
whose rows hold a field named `data` containing an object with a string `url`. The rows stay as
written.

- **That URL names a file the chart did not name.** Today the chart fails with "Chart data file
  … was not read by the preview." After the change it draws the rows as written.
- **That URL names a file the chart also read.** Today the row's field is rewritten with that
  file's contents. After the change the row keeps its field as written, which is what Vega itself
  would see.

No chart that draws correctly today changes.

### `src/core/security/svgSanitizer.ts` (`27c13972`)

- **`collectIds` and `textOf`.** Use an explicit stack in place of recursion, with no depth limit
  and the same visiting order. Every id stays collected, so a reference from a shallow element to
  a deep id is still renamed and not refused. A `title` or `desc` keeps all of its text.
- **`sanitizeNode`.** Walk iteratively, in the same pre-order, so `run.removed` gets the same
  entries in the same order and the "The preview removed from the SVG: …" warning is unchanged.
  Every element is still examined, whatever its depth. An output element is attached to its
  parent only while its level within the picture (the `<svg>` element is level 1) is at most the
  shared nesting bound, 256. Deeper output is not attached, and no warning is added for it: the
  page's depth marker and its `truncated-depth` warning already cover that content, as today.
- **One constant for both sanitizers.** Define the bound in one place and import it in both
  modules. For example, export the constant from `svgSanitizer.ts`, which `html-sanitizer.ts`
  already imports from, and remove the local `MAX_SANITIZER_DEPTH` value there. The
  unused-export check of `just check` stays clean.
- **Why nothing visible changes.** The `<svg>` sits at least two levels below the page root (a
  figure in the body). An element at picture level 255 or deeper is therefore below level 256 of
  the page, where `walkChildren` already puts its marker. The marker goes on a node at page level
  256, which is at most picture level 254, and that node keeps its children.
- Keep `// @implements_req SwRS-MDOKFSTUDIO-DIAG-125` on `sanitizeSvg`.

### `src/core/render/mystContextTags.ts` (`b27fc994`)

Bound the nesting that `splitGroupedContextTagHtml` and `repairGroupedContextTagHtml` re-parse:

- Add a constant `MAX_CONTEXT_TAG_SPLIT_DEPTH = 256` (the owner kept 256, cyber-medium-4-Q2). Its
  comment says why the value is 256: the page sanitizer cuts deeper content anyway (TRUST-036).
- Thread a depth from `repairGroupedContextTagHtml` through `splitGroupedContextTagHtml`, as an
  internal parameter, without changing the signature the renderer calls in `mystRenderer.ts` line
  299. Each split adds one level.
- At the bound, `splitGroupedContextTagHtml` returns `undefined`: the block stays the raw HTML node
  the parser made, as for a block that is not a pair. No diagnostic is added: the content at that
  depth is below the page's cut, which already warns.

This removes the `RangeError`. The worst case becomes at most 257 parses of the block.

Add `// @implements_req SwRS-MDOKFSTUDIO-MYST-013` above `splitGroupedContextTagHtml`, next to its
existing `// @implements_req SwRS-MDOKFSTUDIO-CORE-012`, which stays: the function renders an alert
inside a grouped context tag (CORE-012 S7).

**What stops counting below level 256 (owner-accepted, cyber-medium-4-Q4).** Today a block nested
deeper than 256 context-tag levels is split and parsed all the way down; the page then cuts what is
deeper than 256 levels, so none of it is visible. After the change, the part below level 256 stays
one raw HTML node, which is not parsed as Markdown. The page is the same, but the passes that run
after the "context tags" pass of `mystRenderer.ts` (line 299) no longer see the Markdown inside that
node:

- **Outline**: a heading below level 256 no longer appears in the outline or the table of
  contents.
- **Labels**: a label or anchor defined below level 256 is no longer a target; a reference to it
  from elsewhere in the document no longer resolves.
- **Includes**: an `include` directive below level 256 is no longer expanded, and its file is no
  longer read.
- **Warnings**: a diagnostic that the Markdown below level 256 raised (an unknown directive, a
  missing file, a syntax error) is no longer reported.

"Same page" therefore holds for context-tag nesting of 256 levels or less (MYST-013 S8).

### Requirements (`requirements/`)

Add one scenario to each of four SwRS. In each file, add the matching entry to the frontmatter
`scenarios:` list, list the new tests under `### Verification notes`, and leave the description and
the normative text unchanged.

- **SwRS-MDOKFSTUDIO-DIAG-121** (`requirements/tiers/swrs/diagrams/`): `S6 (refusal): A
  self-referencing specification`.

  | Input | Outcome |
  | --- | --- |
  | A vega-lite fence whose YAML holds one or several aliases inside their own anchor | The figure shows the message "A chart specification cannot contain itself: …" and the Chart source section; the preview does not hang; no data file is read |
  | A YAML spec with an anchor reused elsewhere, not inside itself | The chart draws as today |

- **SwRS-MDOKFSTUDIO-DIAG-122**: `S5 (boundary): The contents of a data file are data`.

  | Input | Outcome |
  | --- | --- |
  | A JSON data file whose rows name a `data` `url`, itself included | The rows are given to the chart as written; no further file is inlined; the preview does not hang |

- **SwRS-MDOKFSTUDIO-DIAG-125**: `S4 (boundary): A deeply nested picture`.

  | Input | Outcome |
  | --- | --- |
  | An svg fence of 20,000 nested `g` elements (under the 400,000-character limit) | The document renders; the picture is cut where the page cuts nesting deeper than 256 levels, with its marker |
  | A picture nested less than 250 levels deep | Rendered as today, warnings included |

- **SwRS-MDOKFSTUDIO-MYST-013** (`requirements/tiers/swrs/myst/`): `S8 (boundary): Deeply nested
  context tags in one HTML block`.

  | Input | Outcome |
  | --- | --- |
  | 4,000 nested context tag pairs with no blank line between them | The document renders; at most 256 levels are split into panels; the content deeper than that is cut by the page's nesting marker |
  | Nested context tag pairs 256 deep or less | Rendered as today: same page |
  | A heading, a label, an `include` directive and an unknown directive nested deeper than 256 levels | Not parsed: the heading is not in the outline, the label does not resolve, the include is not read, no warning is reported for them |

Then:

- Run `just requirements-update` and commit its generated files.
- Add a dated entry to `requirements/tiers/log.md`: "Added DIAG-121 S6, DIAG-122 S5, DIAG-125 S4
  and MYST-013 S8 (cyber findings 27c13972, 3cd47c3d, 806a4db8, f16d9587, b27fc994)".

### Tests

Each new test carries the `// @tests_req` of its scenario. Every test that once hung gets the
`node:test` option `{ timeout: 10_000 }`, so a regression fails instead of blocking the suite.

**`test/core/render/chartData.test.ts`** (`DIAG-121#S6`, `DIAG-122#S5`):

- `parseChartSource` refuses `a: &a\n  b: *a\n  c: *a\n`, `a: &a\n  - *a\n  - *a\n` and the
  single loop `a: &a\n  b: *a\n` with the new message.
- It accepts `base: &b {mark: bar}\nlayer: [*b, *b]` and gives the same value as today: two equal
  objects.
- `chartDataUrls` on a hand-built cyclic object (built in the test, without YAML) returns the URLs
  it can reach and returns at once.
- `chartDataUrls` on an existing acyclic spec returns the same list as before, in the same order.
- `inlineChartFiles` with the self-naming `a.json` of finding 3: `data.values` deep-equals
  `JSON.parse` of the file, and the nested `url` entries are untouched.
- A rows file with a row field `data: {url: "other.json"}` that the chart did not read: no
  exception, and the row is kept as written.
- `inlineChartFiles` with author-written inline `values`: unchanged from today, through the
  existing tests.

**`test/security/svgSanitizer.test.ts`** (`DIAG-125#S4`):

- `sanitizeSvg` on 20,000 nested `<g>` returns an element. Its depth is exactly 256 picture
  levels.
- 200 nested `<g>`, holding an `id` at the bottom, a `url(#…)` reference to it at the top and a
  `<script>` at level 150: the output tree deep-equals the expected full tree. `removed` lists
  `<script>`, and the reference is renamed.
- 300 nested `<g>` with a `<script>` at level 290: `removed` still lists `<script>`.
- A `<title>` holding 3,000 nested `tspan`s around text keeps all of the text.

**A new file, `test/core/render/contextTagDepth.test.ts`** (`MYST-013#S8`). Not
`mystFeatures.test.ts`: it has 1,493 lines of the 1,500 the file-size check allows. The new file
reuses `inlineDocument` and `isTag` from `test/core/render/mystFeaturesSupport.ts`.

- 4,000 nested pairs render without an exception. The test counts the calls to `mystParse` through
  a wrapper, and the count is at most 257.
- 5, 100 and 256 nested pairs render the same panels as the existing S6 and S7 cases do at their
  depth.
- A heading, a label, an `include` directive and an unknown directive placed at level 300: the
  heading is not in the outline, a reference to the label does not resolve, the included file is
  not read and the unknown directive raises no diagnostic (the owner-accepted change of
  cyber-medium-4-Q4, written down so a later change of the bound shows in a test).

**`test/security/trustReq.pageBuild.requirements.test.ts`**: one test of the real path, written
like the existing page-build tests (`renderPreviewDocument`, then `buildPreviewWebviewHtml`, then
parse5):

- A document with a 20,000-deep svg fence and a 4,000-deep context-tag block builds a page.
- The page holds the depth marker text and no `script` element without the page nonce.

### CHANGELOG

Add the `## Unreleased` line of the fix to `CHANGELOG.md`, with its `(CR-…, PR #…)` references, as
`pull-request.guidelines.md` ("CHANGELOG line") requires. Suggested text: "A deeply nested SVG or
context-tag block, a chart spec whose YAML alias points into itself, or a chart data file that
names itself no longer hangs or crashes the preview; a chart spec that contains itself now shows a
message saying so."

### Writing skill, settings, UI

No change to `skills/writing-for-markdown-okf-schema-studio/`, the settings, the cards or the UI.

- The two new bounds sit below the existing 256-level cut, which the skill does not mention.
- The new chart message replaces a hang, or, for a single self-referencing spec, the message shown
  today; a self-referencing spec is not a syntax the skill teaches.

## Out of scope

- The other findings of the report: `cyber-medium-1`, `-2` and `-3`, and `cyber-low`. That
  includes the ReDoS in `styleDeclarations` (`1ef4152e`), which sits in the same file as `27c13972`.
- The recursion of `groupContextTagChildren` on context tags separated by blank lines. It is not in
  the report, and the 256-level page cut already bounds what it shows.
- The `script-src` leftover risk noted in `cyber-analysis/01-intent.md`.

## Evidence

The Verifier checks the following at the pushed head:

1. The new tests above pass, under `just check` and `just preflight`.
2. **Same page before and after.** With a scratch script, render the same documents at the base
   commit and at the head with `renderPreviewDocument` followed by `buildPreviewWebviewHtml`, and
   compare the page HTML byte for byte. Page nonces are normalized; the rendered files are read at
   each commit, not copied. The documents:
   - SVG pictures nested 10, 254, 255 and 300 deep;
   - context tags nested 3, 50, 254, 255 and 256 deep (deeper nesting is the owner-accepted change
     of cyber-medium-4-Q4, not compared);
   - a YAML chart with a non-looping anchor;
   - a JSON chart with a CSV file and a JSON file;
   - the repository's existing chart and SVG fixtures.

   Expected: identical, including the warnings.
3. **The single-loop chart, recorded.** Render a vega-lite fence holding `a: &a\n  b: *a\n` (and
   the same with a `data: {url: …}` beside the loop) at the base commit and at the head. Record in
   the verification report what the figure shows at the base (its message, or a hang, or a chart)
   and that the head shows "A chart specification cannot contain itself: …" with the Chart source
   section (cyber-medium-4-Q5).
4. **No hang or crash.** At the base commit, each case of "The defects, reproduced" hangs or throws.
   At the head, each one returns, all within 10 s together.
5. **No performance cost.** Measure `parseChartSource` on the largest chart fixture and on a
   synthetic 1 MiB JSON spec, at the base and at the head (median of 20 runs). The added walk costs
   at most 10% of the base time. `just perf-kpi` (or the `perf` job in CI) shows no KPI over its
   maximum.

## Decisions (from `02-answers.md` and the umbrella `cyber-analysis/02-answers.md`)

- **Owner's rule of 2026-12-09.** A finding whose fix has strictly no impact on behaviour, on the
  user's cases or on performance is treated automatically. A limit the owner must choose goes to the
  grill, as a question for the Chief of Staff put to the owner by AskUserQuestion, and does not
  block the other findings. Applied here: the owner was asked about the context-tag bound and the
  three changes a real document could see (Q2 to Q5 below).
- **cyber-fix-Q2.** This CR is group (4): recursion and data expansion. The
  `splitGroupedContextTagHtml` finding is in this CR's intake.
- **cyber-fix-Q3.** The spec-writer classes each finding, with the reason (see "Classification").
  None needs its own CR.
- **cyber-medium-4-Q1.** The destination is the running batch batch-13, at once, on the owner's
  word (2026-12-09).
- **cyber-medium-4-Q2.** The context-tag split bound stays at 256 (owner, 2026-12-09, after the
  cost of 32 was explained: a 200 KB block nested 256 deep still costs about 1.9 s, against 267 ms
  at 32). No warning, no skill line, no visible limit. The `CORE-012` marker of
  `splitGroupedContextTagHtml` is right (CORE-012 S7: an alert in a grouped context tag) and stays;
  the spec adds `MYST-013` beside it.
- **cyber-medium-4-Q3.** The rows of a data file are data and stay as written, the one edge of
  "Data stays data" included (owner, accepted change).
- **cyber-medium-4-Q4.** Content nested deeper than 256 context-tag levels is no longer parsed.
  "Same page" holds for nesting of 256 levels or less (MYST-013 S8); the outline, labels, includes
  and warnings below that level stop counting (owner, accepted change).
- **cyber-medium-4-Q5.** Every self-referencing chart spec is refused with the new message, a single
  loop included. The Verifier records what the single-loop cases show at the base commit (owner,
  accepted change).
- **Priority P1** (`01-intent.md`; the owner agreed to P1 for groups 1 and 4).
- **Spec critic: yes** (security fixes of shared code).

## Owner-accepted changes

The three places where a document can render differently after this CR, each chosen by the owner:

1. **Single self-referencing chart spec** (cyber-medium-4-Q5). A vega-lite or vega fence whose YAML
   holds one alias into its own anchor showed, at the base, whatever the Verifier records (Evidence
   3). It now shows "A chart specification cannot contain itself: a YAML alias points back into its
   own anchor." with the Chart source section, and no data file is read.
2. **Data-file rows with `data: {url}`** (cyber-medium-4-Q3). Such rows were followed as chart data
   URLs; they now stay as written ("Data stays data").
3. **Context tags nested deeper than 256 levels in one block** (cyber-medium-4-Q4). The page is the
   same, but the Markdown below level 256 no longer feeds the outline, labels, includes and warnings
   ("What stops counting below level 256").

The CHANGELOG line (see "CHANGELOG") names the first one.
