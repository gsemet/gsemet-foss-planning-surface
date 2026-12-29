## Summary

A reviewer can comment one box, arrow or group of a Mermaid box-and-arrow diagram, but on a PlantUML diagram only the whole diagram could be commented. This change offers the same elements on PlantUML sequence, class, state, component, use case and deployment diagrams written in the document. The diagram source is never changed.

## Deliverables

What can be picked, by diagram type:

| Type | Box | Arrow | Group |
| --- | --- | --- | --- |
| Sequence | participant | message | `box` frame with a title or a colour |
| Class | class, interface, enum | relation | `package`, `namespace` |
| State | simple state | transition | composite state |
| Component, use case, deployment | component, interface, actor, use case, node | link | frame with braces |

Notes, `alt` / `loop` / `opt` blocks, `return`, the marks `<<choice>>`, `<<fork>>`, `<<join>>`, `<<end>>` and ports, the `diamond` of a class diagram, the outer frame of `namespace N.sub`, a relation cut by an association class, object diagrams, what an include or a macro writes, and diagrams kept in a `.puml` file are not targets.

How an element is found:

```mermaid
flowchart LR
  source["Diagram source"] --> reader["PlantUML readers: list elements"]
  svg["Engine SVG (names, lines)"] --> tie["Page: tie drawn to listed"]
  reader --> tie
  includes["Included texts"] --> tie
  tie --> pick["Outline, Comment button, highlight, badge"]
```

## Changes

- New pure readers in `src/core/comments/plantUml*.ts` list the elements of a PlantUML source. The include-line pattern moved to one module used by both the readers and the include handling.
- The page ties each drawn element to one listed element by name, line and ends. An element that cannot be tied to exactly one is not offered. The included texts are kept with the drawing, so a box an include makes is not mistaken for one of the document.
- Creating a comment, **Set target** and the check of a document changed while the comment box is open accept PlantUML diagrams of the document.
- Requirements, the CFM 0.2 draft (one new example), user pages, both agent skills and the glossary say the same.

One existing test assertion changes: a rank test expected no element on a PlantUML diagram of the document, which now lists its participants.

## Approved requirements changed

The owner's review is requested: two sentences of `StRS-MDOKFSTUDIO-REVIEW-002`, approved by the owner beforehand, now name "a Mermaid or PlantUML box-and-arrow diagram" instead of "a Mermaid box-and-arrow diagram".

- Rationale and constraints: "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
- Main paths, path S1, step 1: "the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, and a Comment button appears beside it"

## Impacts

A visible change: outlines, the **Comment** button, highlights and badges now appear on PlantUML diagrams, with the same look as on Mermaid. Before, a PlantUML diagram offered only the whole-diagram comment.

Pictures, light and dark, follow the verification.

## Human decisions

- Only the built-in engine is checked; no real PlantUML JAR was run. With a JAR of one's own, elements stay offered and the risk of a click landing on a neighbouring element is accepted and documented.
- A box an include defines and the diagram also names is not pickable, except when the diagram declares or names it before the include and the included file holds it on another line.
- Object diagrams, notes, `alt` / `loop` / `opt` blocks and the marks listed above keep the whole-diagram comment.

## Autonomous decisions

- A frame without a name (`cloud {`) is not an element; what it holds is.
- What `hide`, `show` or `remove` takes out of the drawing cannot be picked.
- An `extends` or `implements` relation is an arrow whose stored text holds the keyword.

## Blast radius

Grade: 2

Shared code of comment threads and the preview's diagram picking. A plain `git revert` restores the behaviour.

## Test plan

- [x] New or changed tests: core readers (including cost), session, Chromium page, visual and real VS Code scenarios; the real VS Code scenario has not run yet
- [x] Requirements: StRS and SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` at f812bf5 passed every step but one new timing test, which failed under parallel load and was then hardened; at 78337cd the affected test files and static checks passed, and the full `just check` was not repeated
- [x] Review: diff approved at f812bf5, the last changes committed as 78337cd
- [ ] CI green

## Known gaps

- **UNVERIFIED:** Only the built-in engine is checked. No real PlantUML JAR or `plantuml` command was run; with a JAR that counts lines differently, a click can land on a neighbouring element.
- With a JAR and an `!include`, a box of the included file can be offered; its comment lands on the box of that name.
- The engine can draw a diagram of 10 lines or more as the type of the previous drawing on the page. Then nothing is offered on it.
- The real VS Code scenario has not run.
- With `newpage`, participants first written on a later page are not offered.

## Internal references

CR-733 comment-an-element-of-a-plantuml-box-and. Stacked on the pull request for diagrams kept in `.mmd` files (#891).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
