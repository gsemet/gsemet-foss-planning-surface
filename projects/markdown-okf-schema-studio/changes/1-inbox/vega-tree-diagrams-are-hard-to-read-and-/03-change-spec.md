# Make Vega tree charts readable, with links that reach their nodes

Source: `intake/request.md` only. The folder has no `01-intent.md` and no `02-answers.md`, so no decision of the
owner is recorded. What goes beyond the request is marked "proposed" and depends on a question at the end.
Code read at `main` `ea11446b2`.

## Goal

A reader can read the labels of a Vega tree in the light and dark themes, and each curve joins the two nodes it links.

## What happens today

The request names no document. The only Vega tree found in the repository is the example "Vega tree" of
`skills/writing-for-markdown-okf-schema-studio/references/examples.md`. The visual scenarios `diagrams/v27` to `v30`
draw it, through the fixture `gen-chart-theme` generated from that file. Both faults were reproduced by drawing it
with `drawChart` and the fallback theme colours.

| Fault | Cause | Where |
| --- | --- | --- |
| Labels are black in every theme: contrast 1.26:1 on the dark background `#1e1e1e` | The config gives text marks a `color`. Vega-Lite reads it; full Vega reads only `fill`, so its own default, black, applies | Product: `vegaConfig` and `vegaMarkColours` in `src/page/modules/vegaChart.ts` |
| Curves miss the nodes, in both themes | The example draws nodes at (`y`, `x`) to lay the tree from left to right, but its `linkpath` keeps the default (`x`, `y`) coordinates | The example, not the renderer |

So the first fault affects every full Vega chart whose text marks set no `fill`. The second affects only a
specification written like the example. Axis, legend and title text already take the foreground, and so do Vega-Lite
text marks.

Correcting these two faults alone has two side effects, both seen in a drawing:

- The corrected links run through the labels "Studio" and "Core", which sit to the right of nodes that have children.
- The example "Vega treemap" also relies on the black default. With the foreground, its labels on the dark palette
  fall from between 7.5:1 and 11.1:1 to between 1.5:1 and 2.2:1.

## What changes

### 1. Text of full Vega charts (`src/page/modules/vegaChart.ts`)

- `vegaConfig` gives text marks the page foreground (`theme.foreground`) as their default `fill`.
- A `fill` on the mark, or `config.text.fill` in the specification, still wins.
- The Vega-Lite config does not change, nor does the text of axes, legends and titles.

### 2. The example "Vega tree" (`references/examples.md` of the writing skill)

- The `linkpath` transform reads the coordinates the nodes are drawn at: `sourceX: source.y`, `sourceY: source.x`,
  `targetX: target.y`, `targetY: target.x`.
- Proposed (question 2): no link crosses a label. A drawing that does this puts the label of a node with children
  centred above it and leaves the leaf labels on the right. The exact offsets are the Coder's choice.
- The sentence above the example says that nodes drawn with `x` and `y` swapped need the same swap in `linkpath`.

### 3. The example "Vega treemap" (same file)

- Proposed (question 2): its text mark sets `fill: {value: black}`, so its picture stays as it is today. The sentence
  above it says why: text on a coloured mark needs its own colour.
- `SKILL.md` tells authors to "leave colours out". Its "Charts" row gains this one exception, within the length limit
  that `test/core/render/writingSkill.test.ts` checks.

### 4. Requirements and documents

- `SwRS-MDOKFSTUDIO-DIAG-022`, S1: the text marks of a Vega chart use the foreground of the page unless the
  specification sets their colour. Add the verification notes of the new tests.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `docs/user/charts.md`, "Your own `config`": text drawn on a coloured mark of a full Vega chart needs its own `fill`.
- `CHANGELOG.md`, Unreleased: one `fix:` line, which also says that labels with no colour of their own, drawn on
  coloured marks, change colour, and how to set it.

## Out of scope

- Correcting the `linkpath` of a user's own specification: Studio draws what it says.
- Choosing a label colour from the mark under it.
- The categorical palette, and the colours of links and nodes.
- Mermaid trees, treemaps and mindmaps.

## Evidence

Checks on the examples read the shipped `references/examples.md` at the head, not a copy.

- **C1**: `test/page/modules/vegaChart.test.ts`: a full Vega text mark with no colour is drawn in the theme's
  foreground, in light and dark. Fails on the base.
- **C2**: same file: the mark's own `fill` and the specification's `config.text.fill` each win over the default. The
  Vega-Lite config is unchanged.
- **C3**: `check_chart_theme` in `test/visual/capture_chart_theme.py`, on the drawn "Vega tree": every label has the
  page foreground as its fill, with a contrast of at least 4.5:1 on the page background, in `v27` (light) and `v28`
  (dark). `v28` fails on the base.
- **C4**: same check: the tree has 5 links, and each starts at the centre of its parent node and ends at the centre of
  its child node, within 1 px. Fails on the base in both themes.
- **C5** (if question 2 is yes): same check: no link crosses the box of a label in the tree, and the treemap labels
  are black in both themes.
- **C6**: `v29`: the exported HTML file passes C3 to C5 with JavaScript off. `v30`: Restricted Mode passes them too.
- **C7**: the existing tests of `vegaChart.test.ts`, `test/page/chartCsp.test.ts` and `writingSkill.test.ts` pass
  with no assertion weakened. The muted link colour is still checked.
- **C8**: the pull request shows the tree and the treemap before and after, in light and dark, and someone has looked
  at the pictures.
- **C9**: `just check` passes, then `just preflight`, or the pull request's CI is green at the same commit.

## Open questions for the Chief of Staff

1. May the default text colour change for every full Vega chart? Recommended: yes. It repairs all labels drawn on the
   page background. The cost is that existing charts with uncoloured labels on coloured marks become harder to read in
   the dark theme, until their author sets a `fill`. If no, only the tree example gets a colour, sections 1 and 4 and
   C1 to C3 are rewritten, and users' own trees stay unreadable in the dark theme.
2. May this CR also move the parent labels of the tree example and give the treemap example black labels? Recommended:
   yes. Without the first, links strike through two labels. Without the second, a yes to question 1 makes the treemap
   example worse in the dark theme.
3. Is the skill's example the tree the request means? Recommended: yes, as it is the only one found. If the owner saw
   the fault in another document, its `linkpath` needs checking separately.
