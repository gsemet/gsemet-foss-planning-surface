## Summary

A reviewer can comment one box, arrow or group of a Mermaid box-and-arrow diagram, but on a PlantUML diagram only the whole diagram could be commented. This change offers the same elements on PlantUML sequence, class, state, component, use case and deployment diagrams written in the document. The diagram source is never changed.

This pull request is stacked on #912; its head is 823eda0.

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

Two sentences of `StRS-MDOKFSTUDIO-REVIEW-002`, approved by the owner beforehand, now name "a Mermaid or PlantUML box-and-arrow diagram" instead of "a Mermaid box-and-arrow diagram". The owner approved both changes.

- Rationale and constraints: "Selections in diagrams, math, the properties table and open editors offer no comment; picking a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram comments on that element, and a selection inside one code block comments on that exact passage, the source left unchanged in both cases."
- Main paths, path S1, step 1: "the reader clicks a box, an arrow or a group of a Mermaid or PlantUML box-and-arrow diagram, and a Comment button appears beside it"

## Impacts

A visible change: outlines, the **Comment** button, highlights and badges now appear on PlantUML diagrams, with the same look as on Mermaid. Before, a PlantUML diagram offered only the whole-diagram comment.

Before and after, captured at 68d5de9 (before) and 78337cd (after), before the last rebases of the change:

| Before | After |
| --- | --- |
| ![before-pick-message-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/a651be8ee36b79f26511ba50f89ae9dcf3275356/before-pick-message-light.png)<br>A click on a message offers nothing (light). | ![after-pick-message-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/a651be8ee36b79f26511ba50f89ae9dcf3275356/after-pick-message-light.png)<br>The message is outlined and offers Comment (light). |
| ![before-pick-box-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/a651be8ee36b79f26511ba50f89ae9dcf3275356/before-pick-box-dark.png)<br>A click on a component offers nothing (dark). | ![after-pick-box-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/a651be8ee36b79f26511ba50f89ae9dcf3275356/after-pick-box-dark.png)<br>The component is outlined and offers Comment (dark). |

After saving:

| Light | Dark |
| --- | --- |
| ![after-commented-sequence-light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/a651be8ee36b79f26511ba50f89ae9dcf3275356/after-commented-sequence-light.png)<br>The commented message is highlighted. | ![after-commented-component-dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/a651be8ee36b79f26511ba50f89ae9dcf3275356/after-commented-component-dark.png)<br>The commented component is highlighted. |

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

- [x] New or changed tests: core readers (including cost), session, Chromium page, visual and real VS Code scenarios; the PlantUML real VS Code scenario passed in the heavy CI runs (the real VS Code jobs) at 78337cd, 1258c04 and b1374aa, before the last rebase (see Known gaps for what failed in the last one)
- [x] Requirements: StRS and SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` before the first push passed every step but one new timing test, which failed under parallel load and was then hardened; it did not pass as a whole and was not repeated after the rebases, where the files they touched were compiled and tested one at a time
- [x] Review: diff approved at 823eda0 (carried from b1374aa: the last rebase changed only `CHANGELOG.md` context)
- [x] CI green: pull request checks at 823eda0, where the real VS Code jobs are skipped
- [x] Approved requirement sentences: the owner approved the two changes above

## Known gaps

- **UNVERIFIED:** No heavy CI run exists at 823eda0, and the last one of this change, at b1374aa before the last rebase, was red. Besides an audit failure since fixed below this pull request, the checkbox toggle integration step and one table editing acceptance step timed out; no cause was found in the code of this change, and none is proven.
- **UNVERIFIED:** Only the built-in engine is checked. No real PlantUML JAR or `plantuml` command was run; with a JAR that counts lines differently, a click can land on a neighbouring element.
- With a JAR and an `!include`, a box of the included file can be offered; its comment lands on the box of that name.
- The engine can draw a diagram of 10 lines or more as the type of the previous drawing on the page. Then nothing is offered on it.
- A link written in a false `!if` or `!ifdef` branch and drawn by a macro or an include between the same ends is offered, and its comment points at the line in the branch. A box first written in such a branch is not offered.
- With `newpage`, participants first written on a later page are not offered.

## Internal references

CR-733 comment-an-element-of-a-plantuml-box-and. Built on the pull request for diagrams kept in `.mmd` files (#891), now merged.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
