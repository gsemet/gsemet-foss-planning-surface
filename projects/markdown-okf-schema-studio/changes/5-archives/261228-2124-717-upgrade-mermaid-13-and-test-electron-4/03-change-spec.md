# Upgrade mermaid to 13 and @vscode/test-electron to 4

Studio moves to Mermaid 13 and its test runners to `@vscode/test-electron` 4, in one pull request
that replaces Dependabot's #812 and #810. Code read at `origin/main` `3c4322ff`.

**Size and risk.** `@vscode/test-electron` is a version bump. Mermaid is not: version 13 is a rewrite
with a new SVG structure. Fixing the two type errors of #812 is enough to compile, but would leave
the comments on flowchart elements, the theme style sheet and three optional features broken with no
compile error. Most of the work is there.

## 1. Goal, in the user's terms

- My Mermaid diagrams still draw, in my theme, at the compact size, after the upgrade.
- I can still click a box, an arrow or a subgraph of a flowchart to comment it, and the comments
  already on such elements still show on them.
- The release I install says that it moves to Mermaid 13.

Decisions given: every diagram behaviour stays (rendering, theme, comments on flowchart elements);
both upgrades ship in one pull request, from the CR's own branch, in batch-16 before release 1.19.0;
the changelog and the release notes name the Mermaid major version.

## 2. Facts

### 2.1 @vscode/test-electron: slow runner, not a hang, as far as the logs show

- In the cancelled job (run 52119417861) the checkout step took 7 min 37 s, against 14 s in an earlier
  run of the same branch. The unit step then ran about 6.5 min and was cut by the job's 15-minute
  limit (`static-windows-unit`, `.github/workflows/ci.yml`).
- The same job passed with 4.0.0 in that earlier run (52115401433): 5 min 33 s in all, unit 274 s.
- The cut log does not name the test that was running, so a hang is not excluded by that log alone.
  The run was not repeated.
- The jobs that really use the package (`integration`, `acceptance`, `perf`, `stress`) do not run on a
  pull request, so #810 has never been tested on them.
- Version 4 needs Node 24.5 or later (`.nvmrc` says 24; CI had 24.24.0). It replaces its proxy
  libraries with Node's own proxy support, and throws at load when the npm proxy setting does not
  start with `http://` or `https://`. The functions the repository calls keep their names.

### 2.2 Mermaid 13: what differs from 12.4.1

"Seen" means drawn in Chromium with 21 small sources, outside the Studio page, with settings like the
page's. "Guide" means Mermaid's `v13/docs/MIGRATION.md` at tag `mermaid@13.0.0`.

| Subject | 12.4.1 | 13.0.0 | Source |
| --- | --- | --- | --- |
| Configuration read | `mermaid.mermaidAPI.getConfig()` | removed, with no replacement | seen, guide |
| `themeCSS` | style sheet in the SVG | ignored with a warning; the SVG has no `<style>` | seen, guide |
| Colours | style sheet | attributes that read CSS variables declared in the `style` of the SVG root, the font family and size included | seen |
| Box | `g.node`, id `<svg id>-flowchart-<name>-<order>` | `g.node[data-id="<name>"]`, no id | seen |
| Subgraph | `g.cluster`, id `<svg id>-<name>` | `g.cluster[data-id="<name>"]`, no id | seen |
| Arrow | `path[data-et="edge"][data-id]` | `g.edge[data-id]` holding the line, then one `path.marker` per arrowhead; same names (`L_A_B_0`) | seen |
| Arrow label | `g.edgeLabel g.label[data-id]` | `g.edgeLabel[data-id]`, with a 1px bordered, rounded box | seen |
| Diagram type on the root | `flowchart-v2`, `flowchart-elk` | `flowchart` | seen |
| Labels | HTML in `foreignObject` | SVG `<text>`; `<br>` and `<b>` still work | seen |
| Third argument of `render` | element the labels are measured in | accepted and ignored; text is measured with canvas | guide |
| Default layout | `elk` | `layered`; the sizes of the pictures change | guide, seen |
| `layout: elk`, `flowchart-elk` | drawn with ELK | drawn with `layered`, unless `@mermaid-js/layout-elk` is registered | seen |
| `look: handDrawn` | sketched | drawn plain, unless `@mermaid-js/plugin-hand-drawn` is registered | seen |
| `$$x^2$$` in a label | formula | shown as written, unless `@mermaid-js/plugin-math` is registered | seen |
| `fa:fa-car` in a label | an empty `<i>` element | shown as written, unless `@mermaid-js/plugin-icons` and an icon pack are registered | seen |
| Text over 50,000 characters | a picture saying "Maximum text size in diagram exceeded" | an error | seen, guide |
| Most arrows in a diagram | 500 | 5,000 | guide |
| Syntax error | "Parse error on line 3 ..." | "Error at line 2, column 3: ...", with `line` and `column` on the error; lines count from the top of the source | seen, guide |

Bundle in the experiment (one minified file): 12.4.1 5.6 MB; 13.0.0 2.6 MB; `@mermaid-js/mermaid-max`
13.0.0, which holds every plugin, 6.2 MB. The plugins above are MIT, at version 13.0.0. Neither
version made a network request.

## 3. What changes

### 3.1 Dependencies

- `package.json` and `package-lock.json`: `mermaid` `^13.0.0`, `@vscode/test-electron` `^4.0.0`.
- Added, because these features work today: `@mermaid-js/layout-elk`,
  `@mermaid-js/plugin-hand-drawn`, `@mermaid-js/plugin-math`, all `^13.0.0`. They are registered on
  Mermaid before the first drawing and stay in their own chunks, loaded only by a diagram that needs
  them, where the build splits code. `@mermaid-js/mermaid-max` is not used: it also brings plugins
  Studio does not need.
- `@mermaid-js/plugin-html-labels` is not added: Mermaid's guide says it must be off when the SVG is
  shown in an `<img>`, which is how Studio shows it.

### 3.2 Drawing: `src/page/modules/mermaidPreview.ts`

- The list of diagram types that take `useMaxWidth: false` no longer comes from `mermaidAPI`. It
  becomes a list in the code, with a test that fails when an installed diagram type that reads
  `useMaxWidth` is missing from it.
- `themeCSS` is no longer passed. Each of its effects moves to a theme variable or to the repaint step
  (3.3).
- The measure element (`MERMAID_MEASURE_CLASS`) no longer has an effect. It is removed with its style
  rule, and the pinned font family and size reach Mermaid through the configuration only. An author's
  font size must still fit its boxes. `mermaidAuthorSize.ts` stays: it also decides the display scale.
- `COMPACT_SPACINGS` stays at most 60 percent of Mermaid's defaults, read again from version 13. Its
  comment on ELK is corrected.
- The SVG kept in the data URI still has no script, no external address and no HTML.

### 3.3 Theme: `src/page/modules/mermaidTheme.ts`

These results of SwRS-MDOKFSTUDIO-DIAG-002 stay, on the version 13 markup:

- treemap tints of 0.25 (sections) and 0.2 (leaves), and treemap text in the foreground colour, with
  an author's fill and label colour kept;
- the Sankey repaint: the ten default colours become the palette, links are not multiplied with the
  page, an author's `nodeColors` are kept;
- edge labels opaque on the page background, borders of at most 1px, a shadow of at most 1px offset
  and 1px blur (`dropShadow`; the `base` theme of version 13 has none by default).

### 3.4 Comments on flowchart elements: `src/page/modules/diagramElements.ts`

- Boxes, subgraphs, arrows and arrow labels are found by the version 13 markup of 2.2. The line of an
  arrow is the path that is not a `.marker`; an invisible link (`~~~`) is still no arrow.
- `layOut` removes every `style` attribute before it measures. In version 13 the root `style` declares
  the font variables, so the text would be measured at the wrong size. The font family and size must
  survive in the measured copy, without a style in markup, which the page's policy refuses.
- Names do not change, so threads already stored in documents keep their target.
  `src/core/comments/flowchartSource.ts` changes only if its Chromium test shows that version 13 names
  an element differently.

### 3.5 Scripts and build

- `scripts/check-use-case-diagrams.mjs`: the file line comes from the `line` of Mermaid's error. The
  copied Mermaid 12 expressions and the DOMPurify stand-in go if version 13 no longer needs them.
- `scripts/page-bundle.mjs`, `scripts/embed-page-assets.mjs`, `.dependency-cruiser.cjs`: cover the
  `@mermaid-js/*` packages and correct the comments that name version 12 chunks.
- `.gitleaks.toml`: the allowance for `mermaid-*.js` goes if it is stale; `just security-scan` decides.

### 3.6 Test runners

No code change is expected in `test/integration/run-tests.ts`, `test/integration/acceptanceRunner.ts`
or `docs/demo-video/clip-kit/`. The 15-minute limit of `static-windows-unit` stays.

### 3.7 Tests, requirements and documents

- Tests that read version 12 markup are moved to version 13 with the same intent, and the pull request
  says why for each changed assertion. Those that measure `foreignObject` labels must measure the
  `<text>` labels, never pass on an empty list: `test/page/mermaidCompact.test.ts`,
  `test/page/mermaidLabelFit.test.ts`, `test/shared/mermaidImageLabels.ts`,
  `test/shared/mermaidEdgeLabelContrast.ts`, `test/integration/realInput/previewWindow.ts`. Also
  concerned: `mermaidPreviewEntry`, `mermaidTheme`, `flowchartElementsInChromium`,
  `diagramElementsInChromium`, `diagramPickInChromium`, `checkUseCaseDiagrams`, `bundleSplit`.
- Requirements: SwRS-MDOKFSTUDIO-DIAG-001 S4 (HTML labels, measure element), DIAG-002, DIAG-035 S3
  (over the limit), DIAG-045 (its known issue on ELK) and REVIEW-088 to -092 where they name the
  markup; then `just requirements-update` and an entry in `requirements/tiers/log.md`.
- `docs/user/mermaid.md` and the skill `skills/writing-for-markdown-okf-schema-studio/` name what a
  writer sees change.
- `CHANGELOG.md`, under `## Unreleased`: an entry that names Mermaid 13 and what a reader can see
  change. No 1.19.0 release notes exist yet; CR-716 (release-v1-19-0) writes them and names Mermaid 13
  from this entry. If they exist when this CR is delivered, this CR adds the line.

### 3.8 Delivery

One pull request from the CR's own branch. Its body says that it replaces #812 and #810. CR-704
(strs-walks-diagrams) is active in the same batch and may touch the same diagram tests.

## 4. Out of scope

- New Mermaid 13 features: line hops, step edges, text output, `theme: 'auto'`, click callbacks.
- Icon packs, and the `tidy-tree` and `grid` layouts.
- The other open Dependabot pull requests (#809, #811, #840).
- A longer CI limit, or a change to the CI jobs.

## Evidence

Checks read the files at the head under test. "Chromium" means the real page bundle in the headless
browser of `test/page/`.

- **C1**: `just check` passes with both major versions in `package-lock.json`, and `mermaidAPI` and
  `themeCSS` are no longer used in `src/`.
- **C2**: Chromium: for every sample and fixture of `flowchartElementsInChromium.test.ts`, the boxes,
  arrows and subgraphs Studio lists are those Mermaid 13 draws, under the same names.
- **C3**: Chromium: picking a box, an arrow, an arrow label and a subgraph offers a comment on that
  element, and a stored thread on each one, written before the upgrade, shows on it. The outline
  matches the element in the shown picture, labels included. Fails if only the type errors are fixed.
- **C4**: Chromium: with labels as `<text>`, every label fits its shape at 20px and at an author's 28px,
  and the test fails when it finds no label.
- **C5**: Chromium, light and dark: the results of 3.3 hold (treemap tints and text, Sankey palette,
  edge label background and contrast of at least 4.5:1, borders, shadow), and an author's own colours
  win.
- **C6**: Chromium: `layout: elk`, `flowchart-elk`, `look: handDrawn` and a `$$...$$` label are drawn by
  their plugin: the result has no `ELK_NOT_INSTALLED`, `LOOK_REMOVED` or `MATH_NOT_RENDERED` warning
  and differs from the plain drawing.
- **C7**: Chromium: a diagram of each type used in the visual fixtures draws with no violation of the
  page's Content Security Policy and no network request.
- **C8**: `checkUseCaseDiagrams.test.ts`: a broken diagram is reported at its true file line, also after
  a comment line and a directive.
- **C9**: a broken diagram still shows "Unable to render Mermaid diagram. Its source remains available
  below." with Mermaid's message under "Show the parser error".
- **C10**: before and after pictures of the visual scenarios with a Mermaid diagram, in light, dark,
  cream and high contrast, are attached to the pull request, and the differences are listed.
- **C11**: `just security-scan` passes, with no stale allowance. The pull request gives the size of the
  VSIX and of the embed package before and after.
- **C12**: `static-windows-unit` passes on the pull request, and its unit step time is given beside the
  274 s of run 52115401433. If it is cut again, the running test is named before any other conclusion.
- **C13**: `gh workflow run ci.yml --ref <branch> -f heavy=true` is green at the head to merge:
  integration, acceptance, perf and stress run with `@vscode/test-electron` 4, and the performance
  figures stay under their CI maximums with Mermaid 13.
- **C14**: `CHANGELOG.md` names Mermaid 13.

Where the drawing is proven, one line per host:

| Host | Default settings | Settings in the diagram |
| --- | --- | --- |
| VS Code preview | C13 (real window), C2 to C5 | C4 (font size), C6 (layout, look) |
| Embedded Studio (one file, no code splitting) | job `embed` | C6 repeated on the embed package |
| HTML export | visual scenario of the export | the picture is the preview's: no separate check |

## Questions for the Chief of Staff

1. **Default layout.** Mermaid 13 lays diagrams out with `layered` where 12.4 used ELK, so every
   flowchart without its own `layout` changes shape. Keep ELK as Studio's default, or take the new
   default? Recommendation: keep ELK for the types that used it, since every behaviour must stay; the
   price is that ELK loads for each of those diagrams, as today.
2. **Look.** Even so the pictures cannot be identical: labels become SVG text, arrow labels get a
   rounded border, sizes shift. Who accepts the before and after pictures of C10, you or the owner?
   Recommendation: the owner, before the merge.
3. **Text over 50,000 characters.** Mermaid now fails instead of drawing "Maximum text size in diagram
   exceeded". May the reader get Studio's error box with Mermaid's message and the source?
   Recommendation: yes, and SwRS-MDOKFSTUDIO-DIAG-035 S3 changes.
4. **`fa:` icons.** 12.4 left an empty element where the icon stood; 13 shows the text `fa:fa-car`.
   Accept it, hide the text, or add an icon pack? Recommendation: accept it and say so in
   `docs/user/mermaid.md`.
5. **If Mermaid is not ready for 1.19.0**, may `@vscode/test-electron` ship alone first? The intent asks
   for one pull request, so this spec does not split them.
