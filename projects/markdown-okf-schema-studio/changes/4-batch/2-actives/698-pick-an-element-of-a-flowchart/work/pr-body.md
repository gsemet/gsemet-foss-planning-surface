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

- The page messages accept a diagram target for create, retarget and comment box location; a malformed one is dropped. Until now every message with a diagram target was dropped, so the test that asserted it now asserts that only a malformed one is.
- The host writes the markers around the whole block and the target only when the element still stands where it was picked, with the same id or ends. A renamed element is a conflict that keeps the typed text.
- **Set target** writes the target alone, as one undo step. A thread on code or a picture never takes a diagram element.
- New page modules find the element under the pointer, draw the outline and offer the two buttons.
- User guide, glossary, requirements and changelog updated.

## Impacts

- Reading mode, flowcharts only. Edit mode, other diagram types and diagram files are unchanged. There is no keyboard way to pick an element.
- A click on a box without a thread inside a highlighted subgraph now picks the box instead of opening the subgraph's thread.

Before is 1001294, after is 5eaabdf.

| | Before | After |
| --- | --- | --- |
| Click on a box | ![Click on a box, before](https://github.com/user-attachments/assets/da16e1e8-c436-48ba-b232-3d00c4c5cac8) | ![Click on a box, after](https://github.com/user-attachments/assets/de34e9ad-2c54-4b3a-bc90-f435082f525b) |
| Click on a box, dark | ![Click on a box, before, dark](https://github.com/user-attachments/assets/94d8583c-4b52-4a8f-b97b-4576c544b875) | ![Click on a box, after, dark](https://github.com/user-attachments/assets/84afef81-91ec-4cfa-9116-bea5baf84b83) |
| Click on another box with a thread open | ![Click on another box with a thread open, before](https://github.com/user-attachments/assets/a476e906-808d-4e7e-94d9-d6414d7c8ac3) | ![Click on another box with a thread open, after](https://github.com/user-attachments/assets/2a039789-7141-4a9b-adf9-d73885876e64) |
| Click on another box with a thread open, dark | ![Click on another box with a thread open, before, dark](https://github.com/user-attachments/assets/b405e48a-73ab-412a-9f71-e4c8bf442caf) | ![Click on another box with a thread open, after, dark](https://github.com/user-attachments/assets/cf726f60-2036-4a02-be20-dcc91371ea47) |

| | Hover | Comment box |
| --- | --- | --- |
| Light | ![Hover outline](https://github.com/user-attachments/assets/74ba7865-6227-482b-95ba-419741c327d8) | ![Comment box on a box](https://github.com/user-attachments/assets/6197aad9-0e30-41b5-8f8b-2f095be110d6) |
| Dark | ![Hover outline, dark](https://github.com/user-attachments/assets/f6939a95-d4ed-4f9e-be39-f45740341019) | ![Comment box on a box, dark](https://github.com/user-attachments/assets/7ba8ec9b-7eb9-4178-bd14-8962d36663c4) |

- Against the design mock: the outline is dotted, in the theme's focus colour (the mock: dashed blue); **Comment** sits above the element rather than over its corner; the saved highlight keeps the theme's search-match colours (the mock: a stronger orange fill and outline); **Set target** was not in the mock.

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

## Known gaps

- If someone adds a diagram that is not a flowchart above the picked one, inside the same note or list, while the comment box is open, Save is refused although the element did not change. Nothing is written and the typed text is kept.
- The page tests do not prove on their own that a picture or text thread, or a thread without a target around mixed content, offers no **Set target**; the behaviour was checked by hand in Chromium or is refused by a tested host rule.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. It adds page listeners that act before the comment highlights and new host writes into the document; a revert restores the previous behaviour, and comments already written stay readable.

## Test plan

- [x] New or changed tests (they fail on the previous code): at 5eaabdf, run on base 1001294, all 14 Chromium pick tests and 13 session, protocol, style and page tests fail
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 5eaabdf
- [x] Review: passed at 5eaabdf
- [x] CI green: pull request checks and the real VS Code run at 5eaabdf

🤖 Generated with [Claude Code](https://claude.com/claude-code)

