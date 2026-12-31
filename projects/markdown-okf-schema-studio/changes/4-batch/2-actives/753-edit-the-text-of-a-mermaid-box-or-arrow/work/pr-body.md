## Summary

A reader of the preview can already click a box or an arrow of a Mermaid diagram and comment on it, but to fix a typo in its text they had to find it in the source. Now they can double-click the element, edit the text in place, and the diagram is redrawn.

## Deliverables

Double-click a box or a labelled arrow of a flowchart, sequence, class, state or entity-relationship diagram, type, press Enter.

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
- Requirements: one new software requirement and four amended; user documentation in the Mermaid guide, linked from the review comments guide.

## Impacts

- A double-click on a box or a labelled arrow of a diagram opens a text field. A single click behaves as before. There is no button for it.
- A label written over several source lines, or longer than 2000 characters, opens no field. A sequence participant whose name holds a space and has no alias cannot take a label: the save is refused with a message.

## Blast radius

Grade: 2. It writes into the document from the preview and touches the diagram pick and thread code; a revert of the commit restores the previous behaviour.

## Test plan

- [x] New or changed tests (they fail on the previous code): planner, session, page and protocol tests; a real VS Code scenario
- [x] Requirements: SwRS added and amended, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 38900e5
- [ ] Review
- [ ] CI green

## Autonomous decisions

- If the diagram's source changes while the field is open, the save is refused as out of date and the typed text is kept.
- Typed characters that Mermaid reads as formatting or formulas are written as entities, so the drawing shows what was typed; editing a label that draws a formula therefore writes it as plain text.
- A double-click opens the field even while a comment box is already open.

## Known gaps

- The short feature clip and its GIF in the Mermaid guide are not made yet: the storyboard waits for the maintainer's approval.
- **UNVERIFIED:** renaming a sequence participant that an `activate` line names before its first message can change the participant order without being refused.
- The refusal message is unreadable with a dark VS Code theme on the default page theme (and in the reverse pairing).
- A typed text wrapped in a quote and a backtick is drawn without them in sequence and class diagrams.
- CI is not green at 38900e5: one of this change's page tests failed once in the visual job; `static` fails on a dependency advisory that this change does not touch.
- The real VS Code scenario of this change passed at 38900e5; other real VS Code jobs of that run failed and are not yet explained.
