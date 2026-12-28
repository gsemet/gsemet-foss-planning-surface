Short name: `diagram-elements`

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

## Questions of the specification (2026-12-27)

10. diagram-elements-Q10: **A click on an element of a `.mmd` diagram picks it** in reading mode; a click beside every element, or Ctrl/Cmd+click, still opens the file. (Specification question 1.)
11. diagram-elements-Q11: **A reworded message among several between the same ends is "Target not found"**; the reviewer uses Set target. (Specification question 4.)
12. diagram-elements-Q12: **Approved** by the owner (2026-12-27): in `StRS-MDOKFSTUDIO-REVIEW-002`, path S1 step 1, the option of REVIEW-091 becomes "the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, and a Comment button appears beside it". (Specification question 7.)
13. diagram-elements-Q13: **The recommendations of specification questions 2, 3, 5 and 6 are accepted**: a diagram file counts in the rank, even unreadable; stored text as in "Stored text"; `[*]`, concurrent regions and an untitled colourless `box` are not pickable; both drawings of a participant are clickable and highlighted.

## Spec critic of 2026-12-27 (8 findings)

14. diagram-elements-Q14: **The Mermaid change writes both approved sentences with "a Mermaid box-and-arrow diagram"**; the PlantUML change puts in the approved wording "a Mermaid or PlantUML box-and-arrow diagram". The owner approves this intermediate wording.
15. diagram-elements-Q15: **An element that cannot be tied to its source on Mermaid 13** (a sequence `box` frame, an ER `subgraph`) is not pickable in that type; the table, the docs and the evidence say so, the coder reports it before coding the rest, and the rest ships.
16. diagram-elements-Q16: **1.19.0 waits for Mermaid 13**, then these changes (CR-717's split of test-electron alone does not move them).
17. diagram-elements-Q17: **Split.** This change keeps the four new types written in the document. Element comments on diagrams kept in a `.mmd` file (all five types) move to `comment-an-element-of-a-mermaid-diagram-`, stacked on this one; the PlantUML change is stacked on that one. Its subjects leave this specification: diagram files, their rank, the click on a file (Q10), DIAG-007, DIAG-036.

Critic fixes to apply, no question (each change takes those that concern it):
- Finding 4 (`.mmd` change): name in the click evidence the two CR-704 walks of `StRS-MDOKFSTUDIO-DIAG-007#S3` that click the centre of `flow.mmd` (`test/walks/diagrams.test.ts`, `test/integration/acceptance/diagrams.acceptance.ts`); their click must change, and the walk of path S3 covers the new step case.
- Finding 5 (`.mmd` change): name CR-728 (`comment-threads-off-the-host-thread`) in the header with the order between the two; the file rules (who reads, what the kept reads depend on) hold for CR-728's worker listing and planning too.
- Finding 6: a diagram of any type with more than 500 arrows offers no element, as flowcharts today.
- Finding 7: also update `docs/cfm/0.2/index.md` ("a target on an element of any other diagram") and the "Review threads" sentence of the writing skill's `SKILL.md` that names a Mermaid flowchart.

Spec critic: ran on 2026-12-27; none again.

From the PlantUML grill (plantuml-elements-Q2, 2026-12-28): `<<choice>>`, `<<fork>>` and `<<join>>` of a Mermaid state diagram are not pickable either; arrows to them are.

18. diagram-elements-Q18 (Griller, under the small-marks rule of plantuml-elements-Q2): the interface circle of a class diagram (`bar ()-- foo`) is not pickable; its link to `foo` is. (Open question of the specification.)
