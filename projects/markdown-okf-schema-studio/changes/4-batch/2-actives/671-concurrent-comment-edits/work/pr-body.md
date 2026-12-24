## Summary

A writer who sends a comment to Copilot and starts a second one could be told "The document changed meanwhile. Try again." once Copilot saved the file, and trying again from the same box failed again. The second comment is now saved on its passage, even if the passage moved. When the passage itself changed, or on any doubt, nothing is written: the box says why, keeps the text and lets the writer select a passage again.

## Deliverables

```mermaid
sequenceDiagram
  participant W as Writer (comment box)
  participant H as Extension host
  participant F as Markdown file
  W->>H: box opened on a passage (host keeps that text)
  Note over F: Copilot replies to another thread and saves
  W->>H: Save
  H->>H: find the passage in the new text
  alt place is certain
    H->>F: write the comment at the new place
  else changed or doubtful
    H-->>W: keep the text, say why, offer "Select again"
  end
```

- A new comment follows its passage: text, whole block, code passage and picture.
- A typed comment or reply is kept when its thread is removed, when comments are hidden and when the preview page reloads.
- A failed action gives a plain message that names the action, without a raw error or a file path.
- The Copilot canvas applies the writer's edit again by itself when Copilot wrote just before the save, and keeps both replies to one thread.

## Changes

- `src/core/comments/followPassage.ts`: finds a passage of the old text in the new one, or answers "changed" or "doubtful".
- `src/core/comments/mergeEdit.ts` and `src/node-services/copilotCanvas/applyAgain.ts`: apply the canvas writer's edit on the file as it is now.
- `src/session/features/commentBoxes.ts`, `commentPassage.ts`, `commentAnswers.ts`, `src/core/comments/commentFailures.ts`: the text held per open box, the planning on the new text, the plain reasons.
- `src/core/protocol/commentMessages.ts`: three page messages (box opened, closed, located) and the `conflict` field of the comment result.
- `src/page/modules/commentDrafts.ts` and the box and popover views: the typed text kept in the page state.
- `src/core/comments/sameBlock.ts`: when unchanged lines cannot fix the place, accepts a passage only inside its own edited paragraph, list item, table row or code block.
- The user guides of review comments and of the Copilot canvas, the two skill copies of the latter, the glossary and the requirements.

## Impacts

- A refused new comment shows its reason with **Select again** and **Cancel**, and the typed text stays.
- Warnings start with the action, for example "Could not delete the thread: the comments file is read-only".
- Moving the target of a comment, and a reply in a thread written as chips, are still refused when the document changed meanwhile.
- A picture that may not be read now says "a file could not be read", where it said that the document had changed.
- Host time of one Save on a 2 MB document with 400 threads, on one Windows machine, before and after run back to back (median of 7). Before, at 7d73b50: 592 ms unchanged; 90956 ms after a paragraph was appended elsewhere (one run); 654 ms and refused after a paragraph was added above. After, at 9f63a42: 610 ms, 553 ms and 572 ms, all saved. The performance job of the real VS Code CI run passed.

Before (7d73b50) and after (9f63a42), in a real VS Code window:

| Before (7d73b50) | After (9f63a42) |
| --- | --- |
| ![Box that can only say try again](https://github.com/user-attachments/assets/df5952e4-fe02-4371-ad6c-8ce454931186) | ![Refused box with Select again](https://github.com/user-attachments/assets/fdd1b618-a21d-46c2-8238-f46e2d11046e) |
| no Select again before this change | ![Box opened again with the kept text](https://github.com/user-attachments/assets/2a7325fb-6444-4c85-8809-f8689f69e89b) |
| ![Popover closed, typed reply lost](https://github.com/user-attachments/assets/7a4851f8-04a8-4a78-9ccf-4e0ea67f43f9) | ![Popover keeps the reply](https://github.com/user-attachments/assets/49563ce0-6971-4bc0-937b-dc2d76761e1d) |

The two refused states have different inputs: the left one follows a line added above the passage, which is now saved without any alert; the right one follows a rewrite of the passage.

## Approved requirements changed

StRS-MDOKFSTUDIO-REVIEW-002: the sentence on a document that changed meanwhile is replaced, and one sentence is added after it, both word for word as the maintainer approved.

## Blast radius

Grade: 2. It changes how every comment is saved, the preview page's comment editors and the Copilot canvas save path. A plain revert restores the previous behaviour; no file format changes.

## Autonomous decisions

- When the preview cannot be told where a passage is within 15 seconds after a reload, the box opens where it was, with Save enabled.
- After a reload with no thread list, the popover waits 1 second before saying its thread was removed.
- A passage with no certain place is followed only when its own paragraph, list item, table row or code block was edited around it and keeps other words; common English and French words do not count. This is stricter than saving every comment whose paragraph had another word changed (see Known gaps).

## Human decisions

- A repeated passage is followed when the outside changes did not touch it; any doubt is a refusal.
- After a conflict the text waits behind **Select again**, for a new comment and for a reply whose thread is gone.
- Text hidden with the comments is kept, and a page reload opens the box or popover again.
- The canvas applies every edit again, not only comments.

## Known gaps

- A picture whose alternative text alone changed is still accepted, and a comment on a table cell still marks the whole table, as before.
- A passage with no certain place is followed only when its own paragraph, list item, table row or code block was edited around it and keeps other words. A reader could have placed some comments that are refused: a line next to it changed too, most of the other words changed, the block holds no other telling word ("Hello world." changed to "Hello there."), the other cell of a two-column row changed, or the first cell of the row changed.
- Words that do not count as kept are markup, words of one or two characters and a list of common English and French words; in other languages a common word counts, so a sentence written in place of a removed one can take its comment when half of the telling words are shared.
- A picture whose address is written once and stands on the lines of the old one is still accepted by the rule for an older render, even when its own paragraph was removed and another one gained it.
- The canvas refuses when Copilot added lines at the writer's insertion point, even where a reader would see the order.
- The canvas patches its page in place on a resource refresh, so reopening after a replaced page is not exercised there.
- A comment on a link alone in its sentence can be refused after a sentence is added to that paragraph, although the link did not change.
- File error codes other than "access denied" and "not found" are not proved to reach the extension; such an error reads "an unexpected error occurred".
- The WebKit canvas test was not run locally (browser not installed).

## Test plan

- [x] New or changed tests. The new session, canvas and web host tests fail on the previous code, except the canvas test of a resource refresh and the cases of unchanged behaviour. The new page tests and the new real-window test import or drive what did not exist before and were not run there one by one; the reported sequence fails on the previous code in a real window.
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`. Added: SwRS-MDOKFSTUDIO-REVIEW-084 (`src/core/comments/followPassage.ts`, `sameBlock.ts`; `test/core/comments/followPassage.test.ts`, `test/session/concurrentComments.test.ts`) and REVIEW-085 (`src/page/modules/commentDrafts.ts`, `src/session/features/commentBoxes.ts`; `test/page/modules/commentKeptText.test.ts`, `test/session/commentBoxes.test.ts`). Changed: DELIV-044, DELIV-045, REVIEW-013, 015, 017, 018, 027, 038, 048, 049, 050, 069, TRUST-012, 013, 016 and StRS DELIV-006.
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` at 9f63a42 on a loaded Windows machine failed in `release-tests` (2 tests) and `unit` (one 120 s test timeout, one Chromium test file over its 30 minute limit); each of those files passes when run alone, and every other step passed. The new real-window test passed in a real VS Code window at 9f63a42.
- [x] Review: approved at ea6babe6; the rebases that produced 9f63a42 and a81680c approved too
- [x] Verified at a81680c
- [x] CI green at a81680c: pull request checks. Before the restack (at 9f63a42), the [run with the real VS Code jobs](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/51479423810) passed too; it was not run again

## Changed existing assertions

- Refused new comments expect the new "can no longer be found" alert instead of "The document changed meanwhile", since a refusal caused by the document's content now keeps the text.
- Warnings start with "Could not save the comment:" or "Could not send the reply:", the new message form.
- A reply to a removed thread expects its own alert.
- Two page tests expected the popover to close when its thread was gone; the typed text now stays with the "thread was removed" alert.
- The pinned length and digest of the comment styles changed with the new box and popover rules.
- The real-window part and group counts grew by one with the new test.
- The count of page message types grew from 61 to 64, and the message gate test lists the three new messages.

## Internal references

CR-671.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

