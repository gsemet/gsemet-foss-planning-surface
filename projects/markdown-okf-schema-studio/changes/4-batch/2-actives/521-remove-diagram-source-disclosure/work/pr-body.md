## Summary

Every Mermaid and PlantUML diagram carried a collapsed "Diagram source" section under it, and a chart
carried a "Chart source" section in the HTML export. A reader who wants the source reads the Markdown.
A figure that draws now shows no source section; a figure that fails to render keeps it, closed, so a
reader of an exported file does not lose the content. With the built-in PlantUML engine, some failures
are still not recognised and some unusual drawn diagrams show their source (see Known gaps).

## Deliverables

One rule for diagrams and charts, in the preview and in the HTML export:

| Figure state                      | Before                                      | After                  |
| --------------------------------- | ------------------------------------------- | ---------------------- |
| Mermaid or PlantUML, drawn        | "Diagram source" in preview and export      | no source section      |
| Mermaid or PlantUML, failed       | "Diagram source" in preview and export      | unchanged (see gaps)   |
| Chart, drawn                      | "Chart source" in the export only           | no source section      |
| Chart, failed                     | "Chart source" in the export only           | in preview and export  |
| Any figure not yet drawn          | diagrams: source section shown              | no source section      |

The style sheet shared by the preview and the export decides, from the render state already set on the
diagram element:

```css
.myst-mermaid-diagram:is([data-render-state="error"], [data-render-state="unavailable"])
  ~ details.myst-mermaid-source { display: block; }
```

## Changes

- Preview style sheet: the three source sections are hidden, and shown for the `error` and
  `unavailable` render states. The HTML markup is unchanged.
- HTML export: the rule that showed "Chart source" again is removed, so the export follows the preview.
  The exported file needs no JavaScript for this.
- Find bar: it skips a hidden source section of any kind and searches a shown one.
- Built-in PlantUML engine: when it answers with a picture of its own error (the "[From ... (line N) ]"
  banner, an unsupported diagram kind, JSON or YAML data that does not parse, the EBNF "Syntax error!"),
  the figure is now marked as failed, whatever the picture draws around the message (a title, a
  background, a theme). The kind is read from the start line as the engine reads it, so a suffixed
  start word such as `@startjson5`, `@startjsonc`, `@startyaml_x`, `@startebnf2` or `@startEBNF123`
  keeps its kind.
- Requirements, the charts page of the user documentation, the changelog and the tests follow.

## Approved requirements changed

The maintainer agreed to these changes before the work started.

- `StRS-MDOKFSTUDIO-DIAG-001`: the source stays available when the diagram fails to render; the goal
  and the use case diagram no longer promise the source under a drawn diagram.
- `StRS-MDOKFSTUDIO-DIAG-006`: the collapsed "Diagram source" section shows only when the diagram
  fails to render.

## Requirements changed

A short name such as "SwRS DIAG-001" stands for `SwRS-MDOKFSTUDIO-DIAG-001`. Test paths are under
`test/`, source paths under `src/`.

| Requirement                     | Source                                                                                      | Tests                                                                                                                  |
| ------------------------------- | ------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| SwRS DIAG-001 (Mermaid)         | `core/preview/styles/contentBlockStyles.ts`, `core/export/exportStyles.ts`, `page/modules/findIndex.ts` | `page/modules/chartError.test.ts`, `page/modules/findIndex.test.ts`, `visual/scenarioAssertions.ts`, `visual/capture_export_html.py` |
| SwRS DIAG-023 (PlantUML)        | the same three files                                                                        | `page/modules/chartError.test.ts`, `page/modules/findIndex.test.ts`, `visual/scenarioAssertions.ts`                   |
| SwRS DIAG-121 (charts)          | the same three files                                                                        | `page/chartCsp.test.ts`, `page/modules/chartError.test.ts`, `page/modules/findIndex.test.ts`                           |
| SwRS DIAG-123 (failed chart)    | `core/preview/styles/contentBlockStyles.ts`                                                 | `page/chartCsp.test.ts`, `page/modules/chartError.test.ts`                                                            |
| SwRS DIAG-105 (PlantUML JAR)    | markup unchanged                                                                            | `visual/scenarioDefinitions1.ts`, `visual/capture_support.py`                                                         |
| SwRS DIAG-068 (PlantUML file)   | markup unchanged                                                                            | `visual/scenarioAssertions.ts`                                                                                         |
| SwRS DIAG-032 (syntax error)    | `page/modules/plantumlDiagram.ts`                                                          | `page/modules/plantumlDiagram.test.ts`, `page/plantumlErrorPicture.test.ts`                                          |
| SwRS BLOCK-014 (edit clicks)    | behaviour unchanged, wording only                                                           | `page/blockReq.requirements.test.ts`                                                                                   |
| StRS DIAG-009, DIAG-015         | proposed requirements, wording only                                                         | none                                                                                                                   |

## Impacts

- A drawn diagram or chart has no source section under it, in the preview and in exported HTML files.
- A failed chart now shows "Chart source", closed, under its message in the preview.
- In edit mode, the click on the words "Diagram source" is available on a failed figure only.

Before and after screenshots: provisional, to be added.

## Blast radius

Grade: 1. Styles, the find bar's text collection and the render state the built-in PlantUML engine's page
module sets; a plain `git revert` restores the previous
behaviour.

## Autonomous decisions

- A source that the built-in engine answers with a picture of its own error counts as a failed render:
  the picture shows as before and the source stays under it, closed.
- Such a picture is known by its words, not by its layout: the figure failed when the texts of the
  picture, joined and with spaces ignored, write one of the engine's messages more often than the source
  does outside its PlantUML comments. The JSON, YAML and EBNF messages count only when the word written
  right after `@start`, on the source's first start line, begins with that kind, in any case, as the
  engine reads it (`@startjson5` is JSON). A drawn diagram that writes these words therefore stays drawn
  (exceptions in Known gaps).
- The hidden or shown choice is a style sheet rule on the render state, so the export decides the same
  way as the preview.
- The find bar does not search again by itself when a render state changes after a search: a figure
  that fails while the bar is open is matched at the next search.

## Known gaps

Each case below hides or shows the source against the rule. A hidden source was shown before this change.

- A failing JSON, YAML or EBNF diagram counts as drawn, source hidden, when that kind is reached only
  through `!include` (the diagram's own first `@start` line is another one).
- The start line is read as `@plantuml/core` 1.2026.9 was seen to read it: the first line that begins
  with `@start` in lower case, after control characters, spaces or no-break spaces, inside a `/' '/`
  comment of several lines too. The kind word is matched by its start, in any case. Start lines made by
  the preprocessor or by an include, and other characters before `@start`, were not probed; a form the
  engine reads otherwise would be a miss or a false alarm. The broad probe of every style and theme used
  plain start words; suffixed ones were probed on targeted cases only.
- A failing JSON, YAML or EBNF diagram counts as drawn, source hidden, when its start line is preceded on
  that line by a blank the page trims before drawing but the engine does not skip (for example an
  ideographic space at the very start of the block). Read in code, not run.
- A commented-out `@startuml` ... `@enduml` block placed before bad JSON, YAML or EBNF data makes the
  engine draw an empty picture with no error message: it counts as drawn, source hidden.
- A failed diagram counts as drawn, source hidden, when its source also writes the engine's message where
  the error picture does not draw it: in a legend, header or footer of a JSON or YAML diagram; in the
  title or a legend of an unsupported diagram kind; in a title, legend or other text of an empty
  `@startuml` diagram; in the data or rule that fails; after the line where the engine stopped reading;
  on the `@start` line, on a line before it outside a comment or after the `@end` line; in a variable or
  function never used, in an `!if` branch not taken, or in a link tooltip.
- An empty `@startuml` diagram with a `skinparam` line, a `<style>` block, a `scale` line or most bundled
  themes, or with only a title, header, footer, caption, legend or mainframe, is drawn by the engine as an
  empty picture or as those texts, with no error message: it counts as drawn, source hidden.
- A drawn diagram counts as failed, source shown, when its picture writes a message more often than its
  source: a sequence participant named with the banner or the unsupported-kind sentence (drawn twice);
  words produced by the preprocessor (a variable or function used more than once, words joined from
  parts), by an included file or by an escape (`<U+0021>`, `&#33;`); texts drawn one after the other that
  read a message together (the EBNF terminals `Syntax` and `error!`, a JSON title whose formatting splits
  the message); or the marks `/'` and `'/` written inside strings, which are read as a comment.
- Error pictures are recognised as `@plantuml/core` 1.2026.9 draws them; a later engine release that
  writes other messages needs the captured test pictures taken again and the recognition checked.
- Some sources that look wrong (for example `a = "x" ;;` in EBNF) are drawn by the engine without an
  error and count as drawn.
- The picture the engine draws when it crashes could not be produced and is not recognised, and a source
  the engine draws only in part counts as drawn.
- The find bar does not search again by itself when a figure's render state changes while it is open.
- The PlantUML engine in Java (JAR) was not run for the error cases; that path was read in code.
- The test with the real built-in engine needs a browser and is skipped where none starts; a test with a
  stand-in engine, which replays pictures captured from the real one, runs there.
- On an error picture the built-in engine gives no hint about the JAR engine, as before this change, which
  `StRS-MDOKFSTUDIO-DIAG-006` does not describe.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update` (table above)
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at 31251f7: `just preflight` (static stage, Windows) passed: 5576 unit tests (8 skipped),
      116 security tests, 298 and 4 Python tests
- [x] Review approved at 31251f7
- [ ] CI green: pull request jobs and one run with the real VS Code window jobs

🤖 Generated with [Claude Code](https://claude.com/claude-code)
