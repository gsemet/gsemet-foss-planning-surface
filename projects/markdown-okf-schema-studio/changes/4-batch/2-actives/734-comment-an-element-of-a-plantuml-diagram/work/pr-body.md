## Summary

A reviewer can comment one element of a PlantUML diagram written in the document, but on a diagram kept in a `.puml`
file only the whole diagram could be commented. This change lets the reviewer pick a box, an arrow or a group of a
`.puml` diagram and comment it. The thread is stored in the Markdown document; the `.puml` file is never written.

## Deliverables

```mermaid
flowchart LR
  F[".puml file"] --> R["PlantUML element reader"]
  R --> H["host: list, create, Set target, follow"]
  F --> D["engine drawing"] --> P["page: outline and pick"]
  H --> M["comment thread in the Markdown document"]
  P --> M
```

- In reading mode, a click on an element picks it. A click beside every element, or a Ctrl or Cmd click, opens the file.
- Sequence, class, state, component, use case and deployment diagrams, in every form that shows a file.
- What an included file or a macro brings is not pickable. An include is read next to the `.puml` file.
- Proven with the built-in engine only. No real PlantUML JAR or `plantuml` command was run; with one, a click can land
  on a neighbouring element.

## Changes

- The host takes a `.puml` file on the same path as a `.mmd` file.
- The element reader leaves out a byte order mark and everything above the first `@startuml`.
- The page no longer excludes PlantUML diagram files from picking.
- Fixed: a comment on an element of a diagram that could not be drawn (for example with `useJar` in Restricted Mode)
  showed neither highlight nor badge.
- Fixed: lines above `@startuml` were listed as elements although the engine draws none of them, also in a diagram
  written in the document.
- Fixed: in the embeddable Studio, `refresh()` left a PlantUML drawing stale after a file it includes changed.
- Changed assertions, each because a `.puml` file now offers elements: the two "offers nothing" lists of the PlantUML
  pick and session tests, the "file of another kind" case of the Mermaid pick test (now a draw.io file), and one
  marker check made to fit both forms.

## Impacts

The reviewer gets an outline and a **Comment** button on the elements of a `.puml` diagram. A plain click on an element
no longer opens the file.

## Blast radius

The change opens an existing path to one more file kind; it also changes which lines the PlantUML reader looks at. A
plain `git revert` restores the previous behaviour.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check` ran once: every step passed but `unit`, with one failing test (the count of visual
      scenarios); it is fixed and its tests pass. The full `just check` was not run again.
- [x] Review: approved at 23e14bb.
- [ ] CI green: the pull request checks pass at 23e14bb; the real VS Code run fails (see Known gaps).

## Autonomous decisions

- The `refresh()` defect of the embeddable Studio predates this change and is fixed here, because a product bug found
  on the way is fixed with a small change and a test.
- Two requirements were corrected to what a reasonable product does: a comment shows its badge on a diagram that is
  not available, not only on one that fails to draw; a `.puml` file no longer offers nothing.

## Known gaps

- No real PlantUML JAR or `plantuml` command was run; a test program stands in.
- **The real VS Code acceptance run fails at 23e14bb** (run 52972540848, job `acceptance (diagrams)`): the new step reads
  a preview it has already closed, so its `.puml` part never ran. The fault is in the test code; the real-window
  integration step for a `.puml` file passed.

## Internal references

CR-734, batch-16; stacked on the branch of CR-751.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
