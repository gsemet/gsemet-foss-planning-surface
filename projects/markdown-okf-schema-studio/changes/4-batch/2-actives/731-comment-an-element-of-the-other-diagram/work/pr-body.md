## Summary

A reviewer could comment one box, arrow or group of a Mermaid flowchart, but on a sequence, class, state or entity-relationship (ER) diagram only the whole diagram. On those four types too, they can now point at a participant, message, class, relation, state, transition, entity or group, click it, press **Comment** and save; **Set target** moves an existing thread to such an element. The diagram source is never altered.

## Deliverables

| Type | Box | Arrow | Group |
| --- | --- | --- | --- |
| `sequenceDiagram` | participant or actor | message | `box` frame with a title or colour |
| `classDiagram` | class | relation | `namespace` |
| `stateDiagram` | simple state | transition | composite state |
| `erDiagram` | entity | relationship | `subgraph` |

Not targets: notes, `alt` / `loop` / `opt` blocks, start and end points, choice, fork and join points, the circle of a class interface. A diagram with more than 500 arrows, or a source that cannot be read in full, offers no element.

The stored thread keeps its format. For `Alice->>Bob: Hello`, indented by two spaces on line 4 of the diagram:

```text
<target kind="diagram" diagram="1" element="arrow" from="Alice" to="Bob" start="4:14" end="4:20">
: Hello
</target>
```

## Changes

- One entry point chooses a source reader by the first statement; there is one pure reader per type, sharing front-matter and comment handling and the arrow limit.
- The preview ties each drawn shape to its source element. A participant is drawn twice and both drawings are one element.
- Finding a comment again follows the existing order (id or ends, exact text, nearest position). A message reworded among several between the same two ends is "Target not found".
- The draft of version 0.2 of CFM (Collaborative Flavored Markdown, the syntax Studio reads), the user documentation, the writing skill and the review skill describe the new types; a new CFM example renumbers the ones after it.

## Impacts

Threads already stored on flowcharts keep finding their element. Diagrams kept in a `.mmd` file still take only a comment on the whole diagram.

Before (c83b861) on the left, after (cee9df6) on the right; each sheet shows a flowchart beside the four types.

| | Before | After |
| --- | --- | --- |
| Clicked arrow (light) | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/before-sheet-arrow-clicked-light.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/sheet-box-highlighted-arrow-picked-light.png) |
| Clicked arrow (dark) | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/before-sheet-arrow-clicked-dark.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/sheet-box-highlighted-arrow-picked-dark.png) |
| Clicked group (light) | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/before-sheet-group-clicked-light.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/sheet-arrow-highlighted-group-picked-light.png) |
| Clicked group (dark) | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/before-sheet-group-clicked-dark.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/sheet-arrow-highlighted-group-picked-dark.png) |

Both drawings of a participant are highlighted and open the thread (cee9df6):

| Light | Dark |
| --- | --- |
| ![popover light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/participant-popover-light.png) | ![popover dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fe00b1dcfb1d3f06faf6f92cc1ce1f20e4473025/participant-popover-dark.png) |


## Blast radius

Grade: 2. Shared code of diagram comments (reading, finding again, hit testing, highlight) changes; reverting is a plain revert, and threads written on the new types would then show as "Target not found".

## Notes for review

- Chromium, with the locked Mermaid version, ties a sequence `box` frame (`g.box`, numbered in source order) and an ER `subgraph` (`g.cluster`, by its id) to their source, so both can be picked.
- Four older tests used a sequence diagram as the refused type. A sequence diagram is now accepted, so they use a pie chart or a mindmap, which stay refused.

## Approved requirements changed

`StRS-MDOKFSTUDIO-REVIEW-002`, two texts approved by the maintainer:

- "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a group of a Mermaid box-and-arrow diagram comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
- "the reader clicks a box, an arrow or a group of a Mermaid box-and-arrow diagram, and a Comment button appears beside it"

## Autonomous decisions

- The stored text of a sequence `box` frame is what follows the `box` keyword.
- A state diagram using `@{ ... }` on a state offers no element.
- Near a start, end, choice, fork or join point, an arrow within reach can still be picked.

## Also fixed

- A flowchart with a `direction` value starting a later line listed elements Mermaid does not draw (unreleased code).

## Known gaps

- In a composite state, a few statements split over two lines are drawn by Mermaid but make the diagram offer no element.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at cee9df6
- [x] Review: passed, committed as cee9df6
- [x] CI green at cee9df6, the real VS Code jobs included (two acceptance jobs passed on rerun)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
