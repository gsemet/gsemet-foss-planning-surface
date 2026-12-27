## Summary

A review thread can already name a box, an arrow or a subgraph of a Mermaid flowchart, and the preview highlights it, but the preview could not create such a thread: a reviewer could only comment on the whole diagram. In reading mode, a reviewer can now point at an element, click it and press **Comment**, and can move an open thread to another element with **Set target**. The diagram source is never altered.

It completes #837, which reads and shows these comments.

## Deliverables

One pick, from the page to the file:

```mermaid
sequenceDiagram
    participant R as Reader
    participant P as Preview page
    participant H as Host
    R->>P: click a box, an arrow or a subgraph
    P-->>R: dotted outline and Comment button
    R->>P: type and Save
    P->>H: previewCommentCreate (diagram target)
    H->>H: check the element in the source
    H-->>P: markers around the block, target written
```

## Changes

- The page messages accept a diagram target for create, retarget and comment box location; a malformed one is dropped.
- The host writes the markers around the whole block and the target only when the element still stands where it was picked, with the same id or ends. A renamed element is a conflict that keeps the typed text.
- **Set target** writes the target alone, as one undo step. A thread on code or a picture never takes a diagram element.
- New page modules find the element under the pointer, draw the outline and offer the two buttons.
- User guide, glossary, requirements and changelog updated.

## Impacts

- Reading mode, flowcharts only. Edit mode, other diagram types and diagram files are unchanged. There is no keyboard way to pick an element.
- A click on a box without a thread inside a highlighted subgraph now picks the box instead of opening the subgraph's thread.

## Approved requirements changed

`StRS-MDOKFSTUDIO-REVIEW-002`: the description, the normative sentence, the line on selections in diagrams, and one new option in path S1 step 1: "the reader clicks a box, an arrow or a subgraph of a Mermaid flowchart, and a Comment button appears beside it". The owner's review is requested.

## Autonomous decisions

- A press on a flowchart element clears a text selection left standing, which would otherwise block the pick.
- A read-only Studio offers no pick.

## Human decisions

- A click selects the element and a **Comment** button confirms; there is no picking mode.
- Boxes, arrows and subgraphs of Mermaid flowcharts only; one element per thread.
- Picking in reading mode only.
- A click on an element that already has a thread opens that thread, nothing else.
- An element renamed while its comment is written makes Save a conflict that keeps the text.
- On an element, the button is announced "Add a comment on this element".
- The new requirement texts above were approved.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. It adds page listeners that act before the comment highlights and new host writes into the document; a revert restores the previous behaviour, and comments already written stay readable.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 5eaabdf
- [x] Review: passed at 0c9cb4a, carried over a rebase
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
