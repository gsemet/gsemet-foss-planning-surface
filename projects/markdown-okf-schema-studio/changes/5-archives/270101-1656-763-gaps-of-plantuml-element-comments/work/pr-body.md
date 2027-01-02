## Summary

Comments on PlantUML diagram elements shipped with four known gaps: a click could comment a box made by an included file when you draw with your own JAR or `plantuml` command; a long diagram could be drawn as the type of the diagram drawn before it; a link written in a false `!if` branch could take the click of a link a macro or include draws; and a participant first written after `newpage` could not be picked. This closes the four, and keeps the rule: in doubt, an element is not offered.

## Deliverables

```mermaid
flowchart LR
  host["JAR or command render (host)"] -->|"only row numbers in doubt"| page["page: ties a drawing to its source"]
  rule["plantUmlDoubt.ts: can an included text have drawn this?"] --> host
  rule --> page
  page --> engine["built-in engine: forgets the last type before each drawing"]
```

| Case | Before | After |
| --- | --- | --- |
| JAR or command, box of an included file with the name of one of yours | offered | not offered |
| Long diagram drawn after another one | could take its type | drawn as it is alone on a page |
| Link in a false branch, also drawn by a macro or include | offered | not offered |
| Participant first written on a later page | not pickable | pickable, its comment points at that line |

## Changes

- The include rule is one pure module used by the page (built-in engine) and the host (JAR, command). The host keeps the included texts it already reads for the time of the render and writes only line numbers in `data-plantuml-doubted-rows`, which is removed from exports.
- The built-in engine first draws a small `@startjson` before each diagram, so the type of the previous one is forgotten.
- The source reader marks the lines in a branch, and for a sequence diagram reads the participants and frames of later pages.
- CFM specification version 0.3, user documentation, requirements and changelog.

## Impacts

- A JAR or command diagram with an include that cannot be read (standard library, URL, missing file) offers no box and no group.
- No new file is read and the file-read refusals do not change.

A diagram of a dozen messages drawn after a class diagram, before (e4756f3) and after at 6fa6bb7 (carried from 95112cb):

![Before: the sequence is drawn as class boxes](https://github.com/user-attachments/assets/8cc97092-c248-49cd-bfd6-862d8026c4c7)
![After: it is drawn as a sequence](https://github.com/user-attachments/assets/6f72ab10-b230-4ef9-8366-194788ffa078)

A participant first written after `newpage`, before (e4756f3) and after at 6fa6bb7 (carried from 95112cb):

![Before: no pick outline on Depot](https://github.com/user-attachments/assets/649bf429-23e1-4860-bcfa-f252cef210db)
![After: Depot can be picked](https://github.com/user-attachments/assets/ff2afa7e-6910-4991-b18d-a5ad0bdbed32)

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. The PlantUML renderer, its include reader and the page's element tying are shared by preview, `.puml` files and export.

## Autonomous decisions

- With the built-in engine, a link written in a branch is not offered when something else in the source could draw it, rather than risk commenting the wrong line (see Known gaps).

## Known gaps

- With the built-in engine, a link written in a branch is offered only when nothing else in the source can draw a link (no include, call, loop, association class, variable or defined name), even if the branch is true. The engine writes no line on a link, so nothing says which text drew it. Such a link was offered before.
- The real-JAR walk case of the include rule is skipped in CI, whose JAR (PlantUML 1.2020.02) writes no element mark the page reads. It passed in one local run at 6fa6bb7 (carried from 95112cb) with the unmodified PlantUML 1.2026.10 JAR (installed with scoop, removed afterwards).
- A JAR that counts lines in another way can still shift a click, as before.

## Test plan

- [x] New or changed tests (they fail on the previous code): at 6fa6bb7 (carried from 95112cb)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 6fa6bb7
- [x] Review: approved at 6fa6bb7 (carried from 29e622b)
- [x] CI green at 6fa6bb7 (pull request checks)

