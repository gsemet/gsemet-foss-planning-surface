# Comment an element of a PlantUML box-and-arrow diagram

A reviewer points at one box, arrow or group of a PlantUML diagram and comments it, with the same
targets, gestures, states and stored format as for Mermaid. The source is never altered.

Scope (see 02-answers.md):

- PlantUML sequence, class, state, component, use case and deployment diagrams, in a fence, a
  directive or a `.puml` file.
- Not targets (whole-diagram comment): notes, `alt` / `loop` / `opt` blocks, every other diagram
  type, an element that comes from `!include` or a macro, draw.io, Excalidraw.
- A PlantUML JAR of the user's own works when its drawing carries the element information;
  otherwise the whole-diagram comment.
- CFM 0.2 (not published yet) and the user documentation name PlantUML too.

Order: stacked on `comment-an-element-of-the-other-diagram-` (the Mermaid half), itself after CR-717.
Both ship in 1.19.0.

Probe (2026-12-27, built-in engine 1.2026.10): sequence, class, component and state drawings carry
`data-qualified-name` and `data-source-line`; activity, mind map and Gantt drawings carry nothing.
Use case and deployment diagrams were not probed. The jar was not probed.
