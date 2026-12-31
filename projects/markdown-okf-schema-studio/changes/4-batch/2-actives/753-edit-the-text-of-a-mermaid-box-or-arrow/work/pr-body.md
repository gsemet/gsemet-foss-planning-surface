## Summary

A reader of the preview can already click a box or an arrow of a Mermaid diagram and comment on it, but to fix a typo in its text they had to find it in the source. Now they can double-click the element, edit the text in place, and the diagram is redrawn.

## Deliverables

Double-click a box or a labelled arrow of a flowchart, sequence, class, state or entity-relationship diagram, type, press Enter. The clip below (filmed at e247771; the agent in it is scripted) shows a structural change asked by a comment, then a text reworded by a double-click.

![A comment asks an agent to split a box, then a double-click rewords another box](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/44e6914e124ae13d4cb49e40c672e9498f69d427/edit-mermaid-text.gif)

Watch the [MP4](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/e3d9087af5a5461a350226fa5096359171525d2d/edit-mermaid-text.mp4) or the [WebM](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/e3d9087af5a5461a350226fa5096359171525d2d/edit-mermaid-text.webm); Git LFS keeps GitHub from playing the clip from the head, so its files are on the assets branch.

```mermaid
sequenceDiagram
    participant Page as Preview page
    participant Session as Extension session
    participant Planner as Text edit planner
    Page->>Session: previewDiagramTextEdit (block lines, element, new text)
    Session->>Planner: document, element, new text
    Planner-->>Session: text edits, or a reason to refuse
    Session-->>Page: previewDiagramTextEditResult
```

## Changes

- A new planner in the core writes the label alone, adds quotes or entities where the diagram grammar needs them, keeps ids, shapes and styles, and refuses an edit that would change any other element.
- A new page module opens a one-line field over the element on a double-click, whether comments are shown, hidden or turned off.
- One request and one answer message, handled by a new session handler; the write is one undo step that also updates the stored target of the comment threads on the element.
- Requirements: one new software requirement and four amended; user documentation with a short clip in the Mermaid guide, linked from the review comments guide.

## Impacts

- In reading mode, a double-click on a box or a labelled arrow of a Mermaid diagram written in the document opens a text field. A single click behaves as before. There is no button for it.
- A label written over several source lines, or longer than 2000 characters, opens no field. A sequence participant whose name holds a space and has no alias cannot take a label: the save is refused with a message.

Double-click on a box and on a labelled arrow, before (base 9108e58) and after (b6c4dc6, carried to e82ba90: the field on a Mermaid diagram is unchanged):

| | Before | After |
| --- | --- | --- |
| Box | ![before, box](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/44e6914e124ae13d4cb49e40c672e9498f69d427/before-light-box.png) | ![after, box](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/44e6914e124ae13d4cb49e40c672e9498f69d427/after-light-box.png) |
| Arrow | ![before, arrow](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/44e6914e124ae13d4cb49e40c672e9498f69d427/before-light-arrow.png) | ![after, arrow](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/44e6914e124ae13d4cb49e40c672e9498f69d427/after-light-arrow.png) |

A refused text keeps the field open with its reason (b6c4dc6, carried to e82ba90: unchanged):

![refusal](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/44e6914e124ae13d4cb49e40c672e9498f69d427/after-light-refusal.png)

## Blast radius

Grade: 2. It writes into the document from the preview and touches the diagram pick and thread code; a revert of the commits restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): planner, session, page and protocol tests, passed at e82ba90; a real VS Code scenario, passed at e247771 (carried from e247771: documentation only since)
- [x] Requirements: SwRS added and amended, markers in code and tests, `just requirements-update`, checked at e82ba90
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`, at e82ba90
- [x] Local gates: `just check` passed at e82ba90
- [x] Review: inspected, last at e82ba90
- [x] CI green at e82ba90

## Autonomous decisions

- If the diagram's source changes while the field is open, the save is refused as out of date and the typed text is kept.
- Typed characters that Mermaid reads as formatting or formulas are written as entities, so the drawing shows what was typed (a label written as a Markdown string stays Markdown); editing a label that draws a formula therefore writes it as plain text.
- A double-click opens the field even while a comment box is already open.
- Right after a save, no field opens until the new drawing is shown.

## Known gaps

- In the clip, the editor tab shows unsaved changes for a moment after the comment is saved.
- If a document is closed and reopened under a live preview just after a save, a double-click can open no field until the document changes again (from reading the code, not reproduced).
- After an outside edit of the source, a field can briefly open on the old drawing; its save is then refused as out of date and nothing is written.
- No field opens on a diagram kept in a `.mmd` file, on a PlantUML diagram or in edit mode, and there is no keyboard way to open it.
