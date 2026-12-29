# Comment an element of a Mermaid sequence, class, state or ER diagram

A reviewer points at one box, arrow or group of a Mermaid diagram that is not a flowchart and
comments it, as on flowcharts today (CR-696, CR-698; PRs #837, #842). The source is never altered.

Scope (see 02-answers.md):

- Mermaid sequence, class, state and ER diagrams, in a fence, a directive or a `.mmd` file.
  Flowcharts, already shipped, also in a `.mmd` file.
- Same targets, gestures and states as for flowcharts: `box`, `arrow`, `subgraph` (any group), one
  element per thread, picking in reading mode, "Set target", "Target not found".
- Not targets: notes, `alt` / `loop` / `opt` blocks, every other diagram type.
- CFM 0.2 is not published yet: these types are added to it, no new version.
- `StRS-MDOKFSTUDIO-REVIEW-002`: the sentence approved in diagram-elements-Q8 replaces the current one.
  It names Mermaid and PlantUML; this change delivers Mermaid, the next one PlantUML.

Order: after `upgrade-mermaid-13-and-test-electron-4` (CR-717), which changes how the page finds
elements in the drawing. Written and checked against Mermaid 13. The PlantUML half is
`comment-an-element-of-a-plantuml-box-and`, stacked on this one. Both ship in 1.19.0.

Probe (2026-12-27, Mermaid 12.4.1 only, to check again on 13): sequence participants carry
`data-id`; class, state and ER nodes carry ids and their edges `data-id`; each type differs.
