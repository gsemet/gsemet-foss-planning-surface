# CR-731 investigation
Smallest change: one pure reader per diagram type behind one entry point returning readFlowchart's shape; 3 call sites switch; a per-type label test and quote; per-type drawing selectors; two drawn areas for a participant. No protocol, stored format or host change seen.
Questions for the user: open: none (Q15 is settled by the probe).
Risk R1: a participant has two drawings; area, highlight box, outline and popover anchor assume one.
Risk R2: a sequence message is a `<line>`, with no `d` and no `g.edgeLabel`.
Risk R3: sequence, state and ER/class markup needs its own selectors; current ones miss or over-match.
Risk R4: readers must reproduce Mermaid's name counters; one skipped statement ties the wrong element.
Risk R5: Mermaid 13 parsers are hand written; the grammar to mirror is not the one of Mermaid 12.
Risk R6: elementQuote and linkHasLabel are flowchart syntax.
Risk R7: files near the size limit; a fallback if `box` or ER `subgraph` cannot be tied.
Method: read only, static reading of code and of `node_modules/mermaid` 13.0.0. Nothing run in Chromium, no test run.

## First job: the probe

Copy the pattern of `test/page/flowchartElementsInChromium.test.ts` into a temporary `test/page/diagramNamesProbe.test.ts`:

- `openPreviewPage(markdown, {}, "light", undefined, "mermaid")` from `test/page/chartPage.ts`. It bundles the Studio's `mermaidPreview.ts`, so its settings and ELK layouts apply. It returns `undefined` when there is no Chromium: fail loudly then, do not skip.
- One ```` ```mermaid ```` fence per sample; wait until `.myst-mermaid-diagram[data-render-state]` counts all of them; decode each `img` `src` data URI with `DOMParser`.
- Print for every `[data-id]`: tag, class, data-id, data-ast, direct child tags and classes. Print the render state too, so a sample Mermaid refuses is seen.
- Samples:
  - sequence: participant, actor, `as` alias, `@{ "type": ... }`, two `box` frames (one untitled, one without colour), the same ordered pair three times, a self message, a message inside `alt`, `create`/`destroy`, `<<->>`, a `()` central end, a name holding `%`, `@` or `#`;
  - class: relations of every end kind with cardinalities, `bar ()-- foo` and `foo --() bar`, two lollipops, generics, `namespace A.B`, a note, a class written `note0`;
  - state: top and nested transitions written interleaved, two composites, `--` regions, `[*]`, choice, fork, a note, `state "Long" as s`;
  - ER: alias, two relations between the same ends, `subgraph` with a title, nested subgraph;
  - one `look: handDrawn` sample per type, and a sequence with `mirrorActors: false`.
- Run only it: `npm run compile`, then `node scripts/node-test.mjs page out/test/page/diagramNamesProbe.test.js`. No `npm test`, no `test:breakout`.
- Then delete it or turn it into C1 (listed names = drawn names, one for one).

## Files and entry points

Reading the source (`src/core/comments/`):

- `flowchartSource.ts` (547 lines): `FlowElementKind`, `FlowElement`, `Flowchart {elements, offsetOf}`, `readFlowchart` (REVIEW-088). Shared parts to move out: `SourceReader`, `masked` (front matter, `%%{}`, `%%`), `positions`, `MAX_LINKS`, the span-to-element step.
- New: a shared module, `sequenceSource.ts`, `classSource.ts`, `stateSource.ts`, `erSource.ts`, and an entry choosing by first statement.
- Switch `readFlowchart` for the entry at `inFileSource.ts` `findElements` (about line 290), `diagramPassage.ts` `placedDiagrams`, `src/page/modules/diagramHit.ts` `elementsOf`.
- `diagramTarget.ts`: `findDiagramTarget` already gives Q11's order; only its `linkHasLabel` call must become per type (for example `labelled(text)` on the chart; the four new types: text starts with `:`). `isDiagramTarget` and `diagramTargetOf` need nothing.
- Generic, no change expected: `inFileThreads.ts`, `session/features/documentComments.ts`, `commentPassage.ts`, `comments.ts`, `commentCompose.ts`, `diagramSetTarget.ts`, `commentThreadData.ts`.

Page (`src/page/modules/`):

- `diagramElements.ts` (210): `readElements` selectors and `DrawnElement`.
- `diagramHit.ts`: `elementQuote`, `at`, `spotRect`. `diagramOverlay.ts`: one highlight box per thread. `diagramPick.ts` (399): one outline per state, Comment button placed from `spotRect`.

Markup read in the chunks (the probe confirms it):

| Type | box | arrow | group |
|---|---|---|---|
| sequence | `g.participant[data-id=id]` holding the lifeline, `.actor-top`, `.actor-bottom` | `g.message[data-id=m:from>to]`, `#2`, `#3` per ordered pair; `line.messageLine0/1` (path when self), `text.messageText` | `g.box[data-id=box:N]` |
| class | `g.node` (also `.note`, `.interface` = `interfaceN`) | `g.edge.relation`, `id_from_to_N`, N from 1 over all relations | `g.cluster.namespace`, id `A.B` |
| state | node groups with `data-id` | `g.transition` (`.note-edge` apart), `edgeN` | `g.statediagram-cluster` (`.statediagram-region` apart), not `g.cluster` |
| ER | `g.node[data-id=name]` | `g.edge.relationshipLine`, `id_from_to_N`, N from 0 | `g.cluster[data-id=name]` |

Parsers and counters: sequence `chunk-NEUYY4BM` (name escaping of `%>@#` in `chunk-XD3ALAYX`), class `chunk-6MTN5WWP` and `chunk-F7DQX52Q`, state `chunk-IW7RU5DY`, ER probably `chunk-U5SHPE4T`; renderers `diagram-<type>.mjs`, all under `node_modules/mermaid/dist/chunks/`.

## Risks

**R1, two drawings per participant.** Derived from "one element, one area", found by searching `.area`, `holders()` and `boxes`:

- `diagramElements.ts` `DrawnElement.area`: needs the two drawings (`.actor-top`, `.actor-bottom`), never the group's bounding box, which covers the lifeline.
- `diagramHit.ts`: hit test `inside(found.area)`, smallest-area rank, `spotRect`. The Comment button should sit by the drawing clicked, not always the top one.
- `diagramOverlay.ts`: `placeOverElement`, `size` (line 257, stacking rank), one box per thread id in a `Map`.
- `diagramPick.ts`: one outline for hover and one for picked.
- `commentThreads.ts` lines 229, 424, 494 and 552 take the **first** holder of a thread id. A popover opened on the bottom drawing would jump to the top one at the next replan (line 229). Test it.
- `commentPlacements.ts` `holders()`, `marks()` must return both.

**R2, messages.** `lineOf` is `:scope > path:not(.marker)`: add the `line`. The overlay draws `found.line.path` into a `<path d>`, so a line needs `M x1 y1 L x2 y2` built from its attributes. The label is `text.messageText` inside the group. A horizontal line has a zero-height area: check the hit and highlight by the points and `HALF_STROKE`.

**R3, selectors.** `g.node[data-id]` also catches class notes and interfaces (exclude them, or a class named `note0` becomes ambiguous and ties to nothing). State transitions are not `g.edge` and composites are not `g.cluster`. Probe whether the class, state and ER edge path is a direct child and whether `g.edgeLabel[data-id]` exists. Sequence group `g.box` is kind `subgraph`; participant is kind `box`.

**R4, names.** Message counter per ordered pair over every message in source order; `box:N` over every box statement; class relation and interface counters; state `edgeN` over every transition including `[*]`, in Mermaid's traversal order (nested composites: probe it); ER index. The reader must count what it does not offer. Anything it cannot read gives no element.

**R5, grammar.** Read the chunks for `;`, `#` comments and entity codes, `@{}` types, reverse arrows (from/to as written), `:::`, generics, backtick names, `state "x" as y`, ER aliases. The parsers recover from errors: a drawing can be shown for a source the reader must still refuse or read the same way.

**R6, quote and label.** `elementQuote` writes `from text to`, `subgraph ...`. New types need the statement as written (`Alice->>Bob: Hello`, `namespace Shapes`), and the stored text lacks the link kind: an optional `quote` on the element, set by the reader and ignored by `diagramTargetOf`, is the smallest way.

**R7, limits and fallback.** `commentCompose.ts` 792, `commentThreads.ts` 788, `comments.ts` about 762 of 800: put behaviour elsewhere (R1's anchor fix included). `diagramPickInChromium.test.ts` is 1066 of 1500: new cases in new files. Static reading says both Q15 cases can be tied (`box:N`, subgraph `data-id`); if the probe says no, the coder reports before writing the rest, and the table, docs and C1, C2, C5 follow.

Also: 500-arrow limit shared by the readers; linear cost (model `test/core/comments/flowchartSourceCost.test.ts`). Old assertions using a sequence diagram as the refused type change (`diagramTarget.test.ts`, `flowchartElementsInChromium.test.ts` NONE list, `diagramPickInChromium.test.ts`, `diagramCreate.test.ts`). Requirements and docs are as listed in the spec: StRS-MDOKFSTUDIO-REVIEW-002's two texts word for word, with new approval fields, under "Approved requirements changed" in the PR.

## Questions for the user

open: none.

## Evidence plan

- Kind: visible UI behaviour.
- Before (base `origin/main`): on each of the four types a click on an element offers nothing; only the whole diagram can be commented.
- After (pushed head): per type, the outline and Comment button on a click, then the highlight and popover of a stored comment; a participant highlighted on both drawings; light and dark, beside a flowchart for consistency (C13).
- Technique, per `.agents/guidelines/pull-request.guidelines.md` "Screenshots in the PR": targeted visual scenarios in `test/visual/` (model `diagramPickScenarios.ts`, one new fixture) or the CI visual artifacts; the Verifier keeps them in `work/verifier/evidence/`. Run targeted scenarios only, given the machine's memory.
- Also: the probe's name listing, turned into C1; C12's real VS Code test on heavy CI (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- Not shown by pictures: the stored file, retargeting, save and undo (tests C6 and C18 prove them), and a real VS Code window on this machine. No username or home folder in any image.
