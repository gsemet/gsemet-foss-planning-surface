Short name: `plantuml-elements`

Split from `comment-an-element-of-the-other-diagram-` (diagram-elements-Q9: two stacked changes,
Mermaid then PlantUML). The answers below are the ones of that grill.

# Answers

1. diagram-elements-Q1: **Mermaid and PlantUML** (free answer: "mermaid et plantuml"). Which types of each, and what happens to draw.io and Excalidraw: to be asked.
2. diagram-elements-Q2: **Diagrams kept in their own file are included.**
3. diagram-elements-Q3: **Box-and-arrow diagrams**: sequence, class and state for both engines, plus ER (Mermaid) and component, use case and deployment (PlantUML). Every other type keeps the whole-diagram comment.
4. diagram-elements-Q4: **Both engines ship in 1.19.0** ("Les deux avant 1.19.0"), not the recommended Mermaid first.
5. diagram-elements-Q5: **No**: the `alt` / `loop` / `opt` blocks of a sequence diagram are not targets. Groups are frames such as `box`, `package`, `namespace` and a composite state; messages inside a block stay pickable.
6. diagram-elements-Q6: **Notes are not targets.**
7. diagram-elements-Q7: **An element not written in the diagram's own source** (from `!include` or a PlantUML macro) is not pickable: the comment goes on the whole diagram.
8. diagram-elements-Q8: **Approved** by the owner (2026-12-27): in `StRS-MDOKFSTUDIO-REVIEW-002`, the sentence becomes "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
9. diagram-elements-Q9: **Grilled enough**, two stacked changes: Mermaid (after CR-717), then PlantUML.

Destination: running batch batch-16.
Spec critic: yes (what the user sees, a stored format, several areas).

## Answered after the split, in the Mermaid specification (2026-12-27), and valid here

- diagram-elements-Q10: a click on an element of a diagram file picks it in reading mode; a click beside, or Ctrl/Cmd+click, still opens the file.
- diagram-elements-Q11: a reworded message among several between the same ends is "Target not found".
- diagram-elements-Q12: the option of REVIEW-091 approved by the owner names "a Mermaid or PlantUML box-and-arrow diagram".
- diagram-elements-Q13: a diagram file counts in the rank; stored text is the arrow label, else the link, and the box label, else its id.

## Split and questions of the PlantUML specification (2026-12-28)

- diagram-elements-Q14: the Mermaid change writes the approved sentences with "a Mermaid box-and-arrow diagram"; this change puts in "a Mermaid or PlantUML box-and-arrow diagram", as approved.
- diagram-elements-Q16: 1.19.0 waits for Mermaid 13, then these changes.
- diagram-elements-Q17: the Mermaid part is split; this change is now stacked on `comment-an-element-of-a-mermaid-diagram-` (diagram files), itself on the four Mermaid types.

10. plantuml-elements-Q1: **A box an include defines and the diagram also names is not pickable**; the other boxes and the arrow are. (Specification question 1.)
11. plantuml-elements-Q2: **Accepted** (specification questions 2 to 4, and the `box` frame): an arrow from or to the outside is pickable, the outside sign stored as its end, `return` is not; `<<choice>>`, `<<fork>>`, `<<join>>`, `<<end>>` and ports are not pickable, arrows to them are (same rule for Mermaid); object diagrams keep the whole-diagram comment; a sequence `box` frame that cannot be tied to its source is not pickable, the coder reports it and the rest ships.
12. plantuml-elements-Q3: **No check with a real PlantUML JAR** ("Pas de vérification JAR"): only the built-in engine is proven; the specification and docs say so. Nothing is downloaded. (Specification question 5.)
13. plantuml-elements-Q4: **Accepted for a JAR**: with a user's own JAR and an `!include`, a box from the included file may be pickable; the comment lands on the box of that name. (Open question of the revised specification.)
