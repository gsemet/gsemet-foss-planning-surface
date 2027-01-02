# CR-771 investigation
Smallest change (page only): `diagramTextEdit` exposes its `pressAt` test plus an opener; `diagramPick` shows a tooltip with Edit and hint from it; a new `diagramTextStyle.ts` reads the label's box, font and colours; `input` becomes `textarea`; CSS; tests, SwRS, docs, changelog. No host, protocol or core change.
open: none (no question for the user)
Risks: "Geometry derived from the Comment button", "Set target collision", "textarea is not input", "Label box per type", "Wrap width", "Visual references".
Correction to the spec's facts: Mermaid 13 needs no stylesheet. Colours are readable on the layout copy as it is (probe).

## Files and entry points

- `src/page/modules/diagramTextEdit.ts`
  - `pressAt` (l.139) is the one eligibility function. Return it through `DiagramTextEdit`, e.g. `editAt(target, x, y, modified): ((spot: Spot) => void) | undefined`, so the double-click and the button cannot differ. It already covers subgraph, class rows, length, editing/busy/outdated, `.mmd` with `fileEdits`.
  - `open` (l.283) already does makeWay, dropPick, focus and select. At Edit time pass the pick's current `pick.spot` and recompute `diagramPlace`: a patch after the click can replace the diagram element, and `open` takes `same.indexOf(spot.diagram)`.
  - `place` (l.204) sizes and centres the field (`NARROWEST` 160, `PADDING` 16, `textRect` = whole box unless arrow). This is what changes.
- `src/page/modules/diagramPick.ts`
  - `press` (l.281): ask `editAt(target, …)` here, with the click point, and keep the answer on `pick`.
  - `paintButton` (l.169): wrap Comment, Edit and hint in one container (`user-select: none`, or a double-click on the hint selects words and drops the pick).
  - `OWN_BUTTON` (l.31), used by the `pointerdown` and `click` capture handlers (l.367, l.372): the whole tooltip must count as own, hint included, else a press on it drops or re-picks.
  - Give Edit its own attribute, not `data-okf-comment-create` (primary style, and tests count it).
  - The file is 414 lines; a small `diagramTooltip.ts` for build and placement is fine (limit 800).
- `src/page/runtime.ts:244`: hook `edit` from `diagramText` into `installDiagramPick` (599 of 800 lines).
- Label reading: `diagramElements.ts` `readElements` (has `DrawnElement`, cached per drawing) or the new `diagramTextStyle.ts` called from it. It runs in `layOut` (`diagramLayout.ts`), so `getComputedStyle` works there.
- `src/page/features/readonlyControls.ts:16`: add the Edit selector beside `[data-okf-comment-create]`.
- Styles: `src/core/preview/styles/diagramStyles.ts` (field, l.90-120), `reviewCommentStyles.ts:313` (tooltip; Edit takes the look of `div[data-okf-comment-retarget] button`).
- Tests: `test/page/diagramTextEditInChromium.test.ts` (`INPUT` selector; l.391 "no Edit text button in the pick"), `diagramFileTextEditInChromium.test.ts:56`, `test/integration/realInput/diagramTextEdit.ts:17`, `test/embed/copilotCanvas.test.ts:218` (add: no Edit), `test/visual/diagramPickScenarios.ts`, `scenarioIds.ts`.
- Docs and requirements: as the spec lists.

## What the probe found (Chromium, `node_modules/mermaid` 13.0.0, theme `base`, not Studio's ELK config)

- No `<style>` element and no descendant `style` attribute. Labels are SVG `<text>`/`<tspan>` even with `htmlLabels`. Colours are `fill` attributes with `var(--…)` defined in the root `style`, which `layOut` gives back. `style`, `classDef` (colour, weight, size, italic) survive the strip. Text colour is computed `fill`, not `color`.
- Label element: flowchart and state node: its `text`; class `text.title` (weight 700, annotations and members are other `text`s); ER `text.name`; participant and actor `text.actor`; message `text.messageText`; arrow `g.edgeLabel text`.
- Background: node: its shape (`rect`, `polygon`, `path`); arrow: the `rect` inside `g.edgeLabel`; message and stick actor: none, so the page background.
- Line step 17 units at 16px; computed `lineHeight` is `normal`, so take the step from the drawing.
- Scripts: `work/scratch/probe-*.cjs`.

## Risks

### Geometry derived from the Comment button
`ABOVE = 32`, `WIDTH = 90`, `height - 48`, `rect.bottom + 6` (`buttonPlace`, l.159) and, copied, `COMMENT_WIDTH = 90`, `GAP`, `ROOM_ON_THE_LEFT = 120` (`diagramSetTarget.ts:15-17`) all assume one button 90 px wide and one row high. With Edit and the hint: measure the tooltip (`offsetWidth/Height`), shift the group left at the right edge, and place it above by its real height (below when no room) so it never covers the element. Comment keeps its primary look and comes first.

### Set target collision
`paint` (`diagramSetTarget.ts:107-111`) puts it left of Comment when `left >= 120`, else at `left + 96`, which is on top of Edit. `ElementOffer.place` must give the tooltip's whole left and right. The visual assertion "Set target stands beside Comment" (top within 4 px) must stay true.

### textarea is not input
- An input strips CR/LF from a set value; a textarea does not, and a label written over several lines has `\n` in `label.shown`. Set the value stripped, and keep `save`'s `text.trim() === open.shown.trim()` compare, so Enter writes what it writes today.
- Paste and drop: strip breaks before insertion (`preventDefault` + `execCommand("insertText")`) to keep native undo and `maxlength` as today; cancel `beforeinput` `insertLineBreak`.
- `undoKeyInField` and the pick's `input, textarea` guard already handle a textarea.

### Label box per type
The spec's centre (3 px) and "no old pixel" need the label's box, not the element's. A participant has two drawings (`lower`/`twin`), so two label boxes. The field's minimum width and height are the label box times `fit.scale`, even when emptied, also under the 11 px floor (CSS font size = max(11, computed size x scale)). The window clamp must not uncover a visible label. The refusal sits under the textarea and may leave the window for a tall field.

### Wrap width
Measured: flowchart and state boxes wrap at 120 units (`wrappingWidth` default), edge labels at about 200; class names and sequence texts do not wrap. No value is exposed by the drawing: use these constants per kind and diagram type, never below the drawn label's width, times `fit.scale`. An author's own `wrappingWidth` is not followed (accept). ER box wrapping was not measured.
Grow the width with a hidden mirror element (CSSOM styles, the page CSP refuses markup styles); `field-sizing` is not available in every host.

### Visual references
Every picked scenario on a Mermaid box or labelled arrow gains Edit and the hint (`v55`-`v68` of review-annotations; PlantUML ones must not change). Reference pictures and descriptions in `scenarioIds.ts` follow; `src/page` and `src/core` are in the visual scope, so the visual CI jobs run.

## Evidence plan

- Kind: visual UI change in the preview.
- Before and after: the same flowchart with a diamond (neutral text, e.g. `A[Request] --> B{Approved?}`), clicked (tooltip) and double-clicked (field with a long text), light and dark: 8 pictures. Before from a detached worktree of `origin/main`, after at the pushed head, published as `pull-request.guidelines.md` "Screenshots in the PR" says.
- Technique: the Chromium page-test harness (`test/page/diagramPickPage.ts`) or the visual scenarios; crop to the diagram, no username or home path.
- Numbers for C3-C5 (overlap, centre within 3 px, computed font and colour, no old pixel): page tests.
- C7: real VS Code input test through Edit plus heavy CI.
- Cannot be shown: input-method composition and the feel of typing (tests cover the keys); the user guide GIF keeps the old field (out of scope).
