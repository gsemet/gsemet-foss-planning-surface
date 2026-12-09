# Mermaid diagrams: smaller by default and cleaner in every theme

## Goal

The owner reads Mermaid diagrams (a state diagram and a flowchart, screenshots `image.png` and
`image-1.png` in this folder) and finds them too big: a two-state diagram fills the whole column
height, a short flowchart takes several screens. They also look rough: node text sits in the upper
part of its box instead of its middle, edge labels carry a beige box shifted from their text, and
borders and shadows are heavy.

After this change, every Mermaid diagram is drawn smaller (14px text, spacings at about 60 % of
Mermaid's defaults) at its natural size, and looks cleaner in every theme: text centred in its
shape, edge labels without the offset beige box, light borders, lighter shadows, colours from the
active theme (light, dark, cream, high contrast). A size the author sets is always respected.

## Decisions (from `02-answers.md`)

- **Q1, default size: C, natural size, tightened.** Mermaid's font size and spacings are reduced by
  default, through the Mermaid configuration the page passes. No scale-to-fit, no height cap: the
  picture keeps its natural size, and the existing rule stays (a picture wider than the column is
  shown at the column width, a narrower one is not enlarged, SwRS-MDOKFSTUDIO-DIAG-001 S6).
- **Q2, elegance: A.** Node text centred; edge labels without the offset beige frame; lighter borders
  and shadows; colours taken from the active theme (light, dark, high contrast; cream is a preview
  theme mode and is covered the same way).
- **Q3, explicit user size: A.** A size the author sets is always respected; the tightened default
  applies only when the author set no size, read as Q5 says (section 3).
- **Q4, target values (Chief of Staff).** Text 14px (from 16px); spacings about 60 % of Mermaid's
  defaults. The test requires the two diagrams of the screenshots to be at least 20 % smaller in
  natural width and in natural height.
- **Q5, `:width:` (Chief of Staff).** The simpler reading: `:width:` only sets the shown width; the
  drawing keeps the tightened values. A diagram's own Mermaid configuration (font size, spacings)
  still wins over the tightened default.
- **Q6, shadows.** Lighter, not removed.
- Destination: batch-13. Spec critic: not run (owner's choice in the grill; the owner may flip it).

## What changes

### 1. Smaller by default (`src/core/render/mermaidFont.ts`, `src/page/modules/mermaidPreview.ts`)

Today the page passes Mermaid a 16px label size (`MERMAID_FONT_SIZE` in `mermaidFont.ts`) and
Mermaid's own spacings, with `useMaxWidth: false` for every diagram type (`diagramSizing` in
`mermaidPreview.ts`).

- `MERMAID_FONT_SIZE` becomes `"14px"`. It stays the single source of the size: Mermaid's `fontSize`
  theme variable and the `.myst-mermaid-measure` rule of
  `src/core/preview/styles/contentBlockStyles.ts`, where Mermaid measures labels, both read it, so
  labels keep fitting their boxes (SwRS-MDOKFSTUDIO-DIAG-001 S4).
- The configuration given to `mermaid.initialize` adds spacings at about 60 % of Mermaid 12.2's
  defaults for the diagram types whose layout has them: at least `flowchart` (`nodeSpacing` and
  `rankSpacing` 30 from 50, `padding` 8 from 15, `diagramPadding` likewise) and `state` (its
  padding and node and rank spacings, or the equivalents Mermaid 12.2 reads for the state diagram),
  and the same for the other types with comparable spacings (class, ER, sequence `actorMargin` and
  `boxMargin`). The coder reads each default from `mermaid.mermaidAPI.getConfig()` or Mermaid's
  config schema and records the chosen value. The values live in one named constant next to
  `diagramSizing`, merged with it per diagram type, with a comment that says why.
- The spacings enter the drawing key (`diagramKey(themeInput, source)` in
  `src/page/modules/mermaidCache.ts`, SwRS-MDOKFSTUDIO-DIAG-009), as the theme variables and
  `themeCSS` already do: a diagram drawn with the old values is drawn again, never reused.
- No scale-to-fit, no `max-height`: `.myst-mermaid-image` in `contentBlockStyles.ts` keeps
  `max-width: 100%; height: auto; margin-inline: auto`.

### 2. Cleaner in every theme (`mermaidPreview.ts`, `src/page/modules/mermaidTheme.ts`)

The picture is an SVG image (`data:` URI): no page style reaches it. The changes go through the
Mermaid configuration, its theme variables and the diagram style sheet `mermaidThemeCss()` (passed
as `themeCSS`, which does apply inside the image), or through the SVG repaint `repaintMermaidSvg`
when neither can do it. No `!important`, so an author's `classDef`, `style` and `linkStyle` still
win (SwRS-MDOKFSTUDIO-DIAG-005 S6).

- **Node text centred.** In the image, the text of a node label is centred in its shape, vertically
  and horizontally. The screenshots show it near the top of a box taller than the text. The coder
  first finds the cause (candidates, none confirmed: the label measured with a line height or block
  margin in the measure element that the image does not use; the `foreignObject` of the HTML label
  taller than its text; the box padding) and fixes it there, keeping labels whole
  (SwRS-MDOKFSTUDIO-DIAG-001 S4).
- **Edge labels without the offset beige frame.** An edge label shows no box of its own colour and
  no box shifted from its text. Its background, where one is needed to hide the line under the
  text, is the page background colour of the active theme (so it reads as no frame) and covers the
  text, not a box beside it. Edge labels keep a text contrast of at least 4.5:1
  (SwRS-MDOKFSTUDIO-DIAG-005 S5). Mermaid's `edgeLabelBackground` theme variable and the label
  background rule are the expected places.
- **Lighter borders.** Node and cluster borders are 1px at most, in the theme's border colour
  (`--sphinx-preview-border`, already `primaryBorderColor`) or a lighter mix of it.
- **Lighter shadows (Q6).** The shadow under each node in the screenshots stays, lighter: lower
  opacity, or smaller offset and blur, than Mermaid 12.2 draws today; not removed. The coder finds
  where Mermaid draws it (a filter or a `drop-shadow` in its style sheet) and overrides it in
  `mermaidThemeCss()`, with its colour from the theme. In high contrast the shadow may be dropped
  if it hides an edge (forced colours ignore it anyway).
- **Colours from the active theme.** The colours keep coming from the theme variables, with the
  built-in fallbacks of SwRS-MDOKFSTUDIO-DIAG-005 S4. Any new colour (edge label background, border
  mix, shadow) also comes from a theme variable with a fallback, and enters `themeInput` so a theme
  switch draws again. In high contrast (VS Code high contrast themes, and the browser's forced
  colours of the visual campaign), the picture stays readable: text and borders in the theme's
  foreground or contrast border, no fill that hides text.

### 3. Explicit size (Q3, Q5)

An author sets the size of a diagram in one of two ways:

- the `:width:` option of `{mermaid}`, `{figure}` or `{image}` (SwRS-MDOKFSTUDIO-DIAG-135 S4): the
  picture is shown at that width, as today. The drawing itself uses the tightened values like any
  other diagram: one Mermaid configuration for every diagram, no second one;
- values in the diagram's own Mermaid configuration (a `%%{init: ...}%%` directive or a front matter
  `config:` block) that set a font size or a spacing: each value the author sets wins over the
  tightened default of the same name, the others keep the tightened default. When the author sets
  the font size, the labels are measured at that size, so they still fit
  (SwRS-MDOKFSTUDIO-DIAG-001 S4); if that does not hold today, the coder makes it hold.

### 4. Requirements (`requirements/`)

Per `requirements/guidelines/requirements.guidelines.md` and `project.guidelines.md`:

- SwRS-MDOKFSTUDIO-DIAG-001: S4 names the pinned size through `MERMAID_FONT_SIZE` instead of the
  literal 16px; new scenario "A diagram is drawn compact by default" (14px, the tightened spacings,
  natural size, no height cap, S6 unchanged); new scenario "A size the author sets wins" (the rows
  of section 3: `:width:` sets the shown width only, an `init` font size or spacing wins per value).
- SwRS-MDOKFSTUDIO-DIAG-005: new scenario "The picture is clean in every theme" (centred node text,
  edge labels without an offset frame and at 4.5:1, borders at most 1px, a lighter shadow, in
  light, dark, cream and high contrast). S1's table gains the rows of any new colour.
- SwRS-MDOKFSTUDIO-DIAG-009: the drawing key includes the spacings.
- `@implements_req` and `@tests_req` markers on the new code and tests; `just requirements-update`;
  a dated entry in `requirements/tiers/log.md`.
- No StRS changes: StRS-MDOKFSTUDIO-DIAG-001 ("Mermaid diagrams that follow the theme") covers this.

### 5. Writing skill, release notes

- `skills/writing-for-markdown-okf-schema-studio/`: no rendered syntax is added or changed. The one
  line of `SKILL.md` on Mermaid diagrams says that diagrams are drawn compact by default, that
  `:width:` sets the shown width, and that a `%%{init}%%` font size or spacing overrides the
  default, if that line speaks of size at all; otherwise no change.
- The pull request's changelog line, per the pull request guideline: "Mermaid diagrams are smaller
  by default and cleaner in every theme".

## Out of scope

- PlantUML, Vega, Excalidraw and draw.io pictures.
- Zoom, pan, scale-to-fit or a height cap on Mermaid pictures (rejected options of Q1).
- A setting to choose the default size.
- Drawing a diagram that has `:width:` with other values than the tightened ones (rejected reading
  of Q5).
- Removing the node shadow (Q6).
- Mermaid's palette diagrams colours (treemap, Sankey, mindmap...), beyond inheriting the smaller
  font size and borders.
- The known issues of SwRS-MDOKFSTUDIO-DIAG-001 and DIAG-005 not named here.

## Evidence

Every check reads the drawn picture at the head under test, not a stored copy.

1. **Unit, `test/page/modules/mermaidPreviewEntry.test.ts`.** The configuration passed to
   `mermaid.initialize` carries `fontSize` `"14px"` from `MERMAID_FONT_SIZE` and the tightened
   spacings for `flowchart` and `state`, each at most 60 % (rounded up) of Mermaid's default read
   from the Mermaid package at test time; the measure element's rule carries the same size
   (`test/core/preview/previewStyles.test.ts`); the drawing key changes when a spacing changes; a
   diagram with `:width:` is drawn with the same configuration as one without, and its `img` takes
   the width.
2. **Unit, `test/page/modules/mermaidTheme.test.ts`.** `mermaidThemeCss()` holds the edge label,
   border and shadow rules, with no `!important`.
3. **Headless Chromium, a new test next to `test/page/mermaidLabelFit.test.ts`** (same harness,
   `openPreviewPage`, light and dark), on the two diagrams of the screenshots (the connector state
   diagram and the sign-in flowchart, written in the test) and the existing `FLOWCHART_DOCUMENT`:
   - on the two diagrams of the screenshots, the natural width and the natural height of the
     picture are each at least 20 % smaller than before the change (the test draws both
     configurations, or records today's sizes as constants measured on `main` before the change,
     with the commit named in a comment);
   - for every node, the centre of its label text is within 2px of the centre of its shape on both
     axes;
   - for every edge label, its background (if any) contains the text box, is offset from it by at
     most 2px on each side, and its fill equals the page background; text contrast at least 4.5:1;
   - node strokes are at most 1px; every node still carries a shadow, lighter than Mermaid's
     (lower opacity, or smaller blur and offset);
   - an author's `%%{init: {"themeVariables": {"fontSize": "20px"}}}%%` diagram is drawn at 20px and
     its labels fit;
   - every label still fits its box (the existing `cutLabels` check).
   `test/page/mermaidLabelFit.test.ts` still passes unchanged in its assertions.
4. **Visual campaign.** Add a fixture `test/visual/fixtures/NN-mermaid-compact.md` (next free
   number) with the two diagrams of the screenshots, and scenarios in
   `test/visual/scenarioDefinitions1.ts` for light, dark, cream and the high contrast capture of
   `test/visual/capture.py` (forced colours), with the assertions of point 3 that apply to a
   screenshot run (label count, contrast). The existing `mermaid-map-dark`, `mermaid-map-light`
   and `mermaid-map-fallback` scenarios still pass. The gallery images of the new scenarios go in
   the pull request body, before and after.
5. **HTML export.** `test/visual/capture_export_html.py` still passes: the export carries the same
   drawn picture.
6. **Real window.** `test/integration/realInput/previewWindow.ts` (labels fit in the demo flowchart)
   still passes in the heavy CI run.
7. `just requirements-lint`, `just requirements-update`, then `just preflight` green.

## Questions for the Chief of Staff

None: Q4, Q5 and Q6 settled the three questions of the previous draft.
