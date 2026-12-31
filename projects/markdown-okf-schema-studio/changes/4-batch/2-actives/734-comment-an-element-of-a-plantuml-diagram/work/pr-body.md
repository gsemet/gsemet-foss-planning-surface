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
- What an included file or a macro brings is not pickable with the built-in engine (with your own JAR, a box from an
  included file may be, and the comment lands on the box of that name). An include is read next to the `.puml` file.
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
- Changed assertions, each because a `.puml` file now offers elements: the "offers nothing" list of the PlantUML pick
  test, the stored-thread reading test of the core (a thread on a `.puml` file is now looked for in the render), the "file of another kind" case of the Mermaid pick test (now a draw.io file), and one
  marker check made to fit both forms.

- The user pages for PlantUML and review comments, the CFM 0.2 draft, the two agent skills and the glossary describe
  comments on the elements of a `.puml` diagram.

## Impacts

The reviewer gets an outline and a **Comment** button on the elements of a `.puml` diagram. A plain click on an element
no longer opens the file.

The same diagram written in the document (top) and kept in a `.puml` file (bottom). Before is the base without this change, after is this
change at 9f0ce51 (pictures carried from 23e14bb, before the branch was rebased).

| | Before | After |
| --- | --- | --- |
| Box picked, light | ![before, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/6a191364b84a042b8c017281e8bf6fa3e5e7cdcb/before-light-file-box-click.png) | ![after, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/6a191364b84a042b8c017281e8bf6fa3e5e7cdcb/after-light-file-box-click.png) |
| Box picked, dark | ![before, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/6a191364b84a042b8c017281e8bf6fa3e5e7cdcb/before-dark-file-box-click.png) | ![after, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/6a191364b84a042b8c017281e8bf6fa3e5e7cdcb/after-dark-file-box-click.png) |
| Saved comments | none | ![after, light](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/6a191364b84a042b8c017281e8bf6fa3e5e7cdcb/after-light-highlighted.png) ![after, dark](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/6a191364b84a042b8c017281e8bf6fa3e5e7cdcb/after-dark-highlighted.png) |

## Blast radius

The change opens an existing path to one more file kind; it also changes which lines the PlantUML reader looks at. A
plain `git revert` restores the previous behaviour.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: two user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 40d536d, before the last rebase.
- [x] Review: approved at 9f0ce51.
- [x] CI green: every pull request check passes at 9f0ce51.

## Autonomous decisions

- The `refresh()` defect of the embeddable Studio predates this change and is fixed here, because a product bug found
  on the way is fixed with a small change and a test.
- Two requirements were corrected to what a reasonable product does: a comment shows its badge on a diagram that is
  not available, not only on one that fails to draw; a `.puml` file no longer offers nothing.
- The page tests of the `.puml` diagrams run in the second visual job, because the first one no longer had room for
  them within its time limit. No time limit was raised.

## Known gaps

- No real PlantUML JAR or `plantuml` command was run. A test program stands in.
- The real VS Code run at 9f0ce51 is not green. Only `acceptance (lifecycle-sync)` failed, and the `report` and `checks` jobs that follow it (run 52994796051), in a test
  this change does not touch; `main` has shown the same failure (run 52261775744). The `.puml` steps passed.
- The first visual job has little time to spare. It took 11 minutes 24 seconds of its 12 at 9f0ce51.
- `just check` was not run again after the last rebase. The pull request checks cover that head.

## Internal references

CR-734, batch-16; stacked on the branch of CR-751 (which now holds CR-753).

🤖 Generated with [Claude Code](https://claude.com/claude-code)
