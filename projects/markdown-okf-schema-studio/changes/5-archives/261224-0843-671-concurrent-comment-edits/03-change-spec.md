# Keep review comments editable during concurrent changes

## Goal

A writer sends a first comment to Copilot, then starts a second one. Copilot answers the first thread and saves the same Markdown file while the second box is still open. Today Save can answer "The document changed meanwhile. Try again.", and trying again from the same box fails again.

After this change:

- the second comment is saved on its passage, even if the passage moved, and Copilot's reply stays;
- when the passage itself changed, or on any doubt, nothing is written: the box says why, keeps the text, and lets the writer select a passage again;
- a typed comment or reply is not lost silently when its thread is removed, comments are hidden or the page reloads;
- a failed action gives a plain message that names the action;
- the Copilot canvas applies the writer's edit again by itself when Copilot wrote just before the save.

The stale-write checks stay. They are completed, not removed.

## How it works today

Read at `ea6babe6`.

- **New comment.** `handleCreate` (`src/session/features/comments.ts`) accepts a selection of an older render only if its text is still at the sent lines and appears nowhere else (`onlyPassage`, `src/core/comments/inFilePlacement.ts`). A passage that moved, or one "Yes" cell among ten, is refused. So is every whole-block comment. `planImageThread` (`imageComments.ts`) has its own check for pictures, and `placedTargetBlock` (`documentComments.ts`) checks code passages.
- **Change during the save.** `editDocument` (`documentComments.ts`) refuses any action when the document changes between its plan and its write.
- **Page.** `commentCompose.ts` keeps the refused text, but the box stays tied to the old selection. `commentThreads.ts` closes the popover, typed reply included, when its thread is gone, when comments are hidden, and when a new comment box opens (`beforeOpen`).
- **Messages.** `CommentsController.refuse` always says "The comment was not saved: …", for Resolve and Delete too, and adds the raw error, which can hold a full path.
- **Canvas.** `CanvasDocument.save` (`src/node-services/copilotCanvas/document.ts`) refuses a save when the file is no longer the version the page holds. The page then pauses saving and offers the draft (`failure` in `src/host-web/canvasClient.ts`).

`comments.ts` has 777 lines and `commentThreads.ts` 767, for a limit of 800: the new logic goes into new modules.

## What changes

### 1. A new comment follows its passage

**The rule.** The host compares the text the box was opened on with the current text. It accepts the comment when both are true:

- the outside changes did not touch the passage, from its first to its last character;
- the new place of the passage is certain.

Otherwise it refuses and writes nothing. A comment that today's rule accepts is still accepted.

**When a place is certain.** The passage sits in a run of lines that is the same in both texts, and that run holds a line found only once in each text both above and below the passage. The passage's own line counts for both when it is unique. The run may have moved as a whole.

- A passage whose lines did not change follows this way, even if its text exists elsewhere.
- When another word of the same paragraph, or another line of the same code block, changed and the first case does not apply, the passage is accepted only if its source text appears exactly once, in both texts, between the nearest unchanged unique lines above and below.
- Anything else is a doubt: for example, identical rows with one of them added or removed and no unique line between them.
- A change of line endings alone is not a change of the passage.

A plain line diff is not enough. It pairs identical lines arbitrarily, and `lineHunks` (`src/core/mapping/lineDiff.ts`) merges everything into one hunk on very different texts. The change events are not used to say what was touched either. The assumption, not checked, is that VS Code can report an outside save as one large change; the real-window test records what the reload reports.

**Where it goes.** A new pure module in `src/core/`, shared with the canvas (part 5). It takes the old text, the new text and a range, and returns the new range, "changed" or "doubtful".

**One rule for the four kinds of comment:**

| Comment on | What must be untouched |
| --- | --- |
| Text | The selected passage |
| A whole block | The whole block |
| A passage of code | The selected passage; another line of its code block may change, as for text |
| A picture | The source that writes the picture, address included |

Once the passage is found, the existing planners run with its new lines (`planNewThread`, `placedTargetBlock`, `planImageThread`). For a passage of code, its positions inside the block (`CodeTarget`, `src/core/comments/codeTarget.ts`) are computed again first: a line added above it in the block moves them, and `placedTargetBlock` checks them exactly. The other checks of the planners still apply.

**The old text.** The host must hold the text of the render a box names for as long as that box is open, however many changes arrive. A box hidden by part 4, or one that a page reload closes and opens again (part 2), counts as open. Memory stays bounded: at most one text per open or kept box, not a history. The page may tell the host when a box opens and closes. Such a message is validated in `src/core/protocol/` like the others. If the host no longer has that text, today's rule decides whether the comment is accepted; if it is not, the box goes to the conflict state of part 2.

**A change during the save.** For create, reply, resolve, reopen and delete, `editDocument` plans again on the new text, a small fixed number of times, instead of refusing at once. A reply, a resolve or a delete finds its thread by its ID. If the changes never stop, a new comment goes to the conflict state of part 2, and the other actions are refused with today's message. Two actions keep today's behaviour and today's message, and are still refused when the document changed meanwhile: moving the target of a comment (`previewCommentRetarget`), and a reply in a thread written as chips (`previewThreadReply`, SwRS-MDOKFSTUDIO-REVIEW-031).

**Cost.** The comparison runs only when the document changed since the box opened. The budgets of SwRS-MDOKFSTUDIO-REVIEW-051 still hold.

### 2. "Select again" after a real conflict

Visual reference: `prototypes/01-refused-comment-draft/index.html`, variant A. The mock is in French, its text area is read-only and its selection is painted; the product is in English and the text stays editable.

**When.** Every refusal of a new comment caused by the document's content ends in this conflict state, never in "Try again." with Save:

| Refusal | Alert (texts in part 6) |
| --- | --- |
| The passage changed or disappeared | "This passage changed while you were writing." |
| The place of the passage is doubtful | "can no longer be found for sure" |
| The host no longer has the old text and today's rule refuses | "can no longer be found for sure" |
| A planner's own check fails where it answers "The document changed meanwhile. Try again." today (`placedTargetBlock`, `planImageThread`) | "can no longer be found for sure" |
| The changes never stop during the save | "can no longer be found for sure" |
| No marker can be placed there (`CANNOT_PLACE_COMMENT`) | Its own reason, word for word: "The comment cannot be placed here." |

**What the writer does:**

1. The box stays open with the quote and the text. Under the text, an alert says why. **Select again** and **Cancel** replace Save and Cancel.
2. **Select again** folds the box. The text waits while the preview stays open, including through a Refresh of the page.
3. The writer selects a passage, and the usual **Comment** button appears.
4. The next comment box opens on the new passage with the text already in it, and with Save and Cancel. This holds for every way to open one: the button, the shortcut, the Thread action of a block, frames drawn on a picture.

Details:

- In such a box, before or after the fold, **Cancel** asks "Discard this comment?" and drops the text only on Discard. Cancel in an ordinary box still closes at once.
- Escape and a press outside keep their current question.
- The text leaves memory only when its comment is saved or the writer discards it.
- A waiting text belongs to its document. When the preview shows another document, a box opened there is empty; the text comes back only in a box of its own document.
- If a second text of the same document is folded while one is waiting, both are kept: the next box takes the older one, the box after it takes the other.
- The answer of the host says that it is a conflict, with a field of `previewCommentResult`. The page never recognises a conflict by its wording.
- Any other refusal keeps Save, as today: a read-only file, an open Markdown edit, a file error, a document that already holds the maximum number of threads (selecting again would not help).

**When the page reloads while a text is typed.** A reload is any render that replaces the page while the preview stays open: the Refresh button, the Refresh Preview command, the refresh of the resources in the canvas (part 5). The typed text survives it, in a new comment box as in the reply field of a popover:

- The box opens again by itself with the text, on its passage, found by the rule of part 1 from the text the box was opened on. Save and Cancel work as before. The frames drawn on a picture come back with their box, since Save needs one.
- If the passage changed or its place is doubtful, the box opens in the conflict state above, with the alert of its case and **Select again**.
- The popover opens again on its thread with the typed reply. If the thread is gone, it opens in the state of part 3.
- A box or a popover already in a conflict state comes back in that state. A text folded by **Select again** keeps waiting. A text hidden by part 4 stays hidden and kept.
- If the reload falls between Save (or Reply) and the answer of the host, the answer still counts: a saved text does not come back, a refused one comes back with its reason.
- An editor with no typed text closes, as today.

### 3. A typed reply whose thread is gone

Visual reference: `prototypes/02-reply-thread-gone/index.html`, variant A.

- When the thread is removed, or its comments file deleted, while a reply is typed, the popover stays open. It shows the text, the alert, **Select again** and **Cancel**. The messages, Resolve, Delete and Reply are gone.
- **Select again** works as in part 2: the text becomes a new comment on the passage selected.
- A reply sent just before the thread disappeared ends in the same state when the host answers that the thread no longer exists.
- If the thread is posted again before the writer acts (an editor that deletes and rewrites the file), the popover becomes the normal one again, with the text.
- If the thread still exists but has no place on the page for a moment, the popover stays with its text.
- Opening a new comment box (Ctrl/Cmd+Alt+M) over a typed reply no longer drops it: the popover asks "Discard this reply?" first, and the new box does not open.
- With no typed text, the popover closes as today.

### 4. Hidden comments keep the typed text

This applies to the Comments button of the toolbar and to the `preview.showComments` setting.

- Hiding comments closes the new comment box or the popover without a question. A press on the Comments button is no longer a press outside for these two editors.
- Showing comments again brings the editor back with its text: the box on its passage, the popover on its thread. If the thread went away meanwhile, the popover comes back in the state of part 3.
- If another box is open at that moment, the kept one comes back when that box closes.
- An answer of the host that arrives while comments are hidden counts: a saved comment does not come back, a refused one comes back with its reason.
- An editor with no typed text closes and does not come back, as today.

### 5. The Copilot canvas applies the edit again

**On a conflict**, `CanvasDocument.save` reads the file again and applies the writer's edit to it, then saves. This holds for every edit: a comment, a ticked task, a block.

- The edit is what differs between the text the page started from and the text it sends.
- It is applied when the outside change touched other lines and each place of the edit is certain, by the rule of part 1. Two different neighbouring lines are two places. The same line, or two insertions at the same point, are the same place.
- **Exception, both replies kept.** When the writer and Copilot replied to the same thread, the writer's reply is added after Copilot's with `planReply`.
- Before writing, the host reads the threads of the result. If a thread became invalid or orphaned that was neither in the file nor in the writer's text, the edit is refused.
- A new conflict during this save starts the same steps again, a small fixed number of times.

**When it cannot be applied without doubt**, today's behaviour stays: downloadable draft, automatic saving paused, nothing overwritten, same message.

**What must not break:**

- **The next save.** After an edit is applied again, the page still shows a text without Copilot's change. If it took the new version number with that old text, its next save would erase Copilot's reply. The page must therefore keep naming the text it really holds until the saved text is on screen, and the host must know that text to compare with. Edits already waiting in `writes` follow the same rule.
- **The texts the host remembers** are bounded in number. An unknown starting text gives today's refusal.
- **Recovery.** Every replaced file still goes to `.studio-recovery/`, and the journal records the version really replaced. `saveCanvasFile` still never replaces a competing file.
- **Notifications.** The writer's comment notifies once. Copilot's reply never notifies.
- **The refresh.** The one-second refresh puts the Studio in read-only mode for a moment. A comment saved at that moment must not be refused for that reason. When the refresh goes through `setText`, an open box or a typed reply must keep its text. A refresh of the resources (`studio.refresh()` in `canvasClient.ts`) replaces the page: the box or the popover opens again with its text, as part 2 says for a page reload, also when the same refresh brings a new text of the document.

The header shows "Saved." as for any save.

### 6. Plain failure messages

The warning is "Could not <action>: <reason>":

| Action | Start of the warning |
| --- | --- |
| New comment | `Could not save the comment: ` |
| Reply | `Could not send the reply: ` |
| Resolve | `Could not resolve the thread: ` |
| Reopen | `Could not reopen the thread: ` |
| Delete | `Could not delete the thread: ` |
| Move the target | `Could not move the comment: ` |

The alert inside the box or the popover keeps showing the reason alone, next to the button just pressed.

File errors become short reasons. A reason names the comments file only when the error comes from that file:

| Error | From the comments file | From another file (a picture, the document) |
| --- | --- | --- |
| Access denied (`EACCES`; assumed: `EPERM`, `EROFS`, VS Code `NoPermissions`) | `the comments file is read-only` | `a file could not be read` |
| File in use (assumed: `EBUSY`, VS Code `Unavailable`) | `the comments file is in use by another program` | `a file could not be read` |
| Disk full (assumed: `ENOSPC`) | `the disk is full` | `the disk is full` |
| Any other error | `an unexpected error occurred` | `an unexpected error occurred` |

- Only `EACCES` and "not found" (`ENOENT`, VS Code `FileNotFound`) are proved to reach the session with a code. The codes marked "assumed" are not: an error that arrives without a known code reads `an unexpected error occurred`. "Not found" keeps its handling of today (`isFileNotFound`).
- `answer` catches the errors of every file an action reads, not only those of the comments file. The code that reads or writes the comments file therefore marks its errors as such; the file is never guessed from the text of the error.
- The raw error goes to the log of the extension (`host.logger`) only. No message shows a raw error or a file path; the name of the comments file alone is allowed.
- Reasons that are already plain stay word for word ("This file is read-only in VS Code.", "The comment cannot be placed here.").
- The mapping covers the errors caught in `answer` and in `createCommentStore` (`src/core/comments/commentStore.ts`), and the warning shown when a moved thread stays in its comments file.

New alert texts:

| Case | Text |
| --- | --- |
| The passage changed or disappeared | `This passage changed while you were writing. Your text is kept.` |
| The passage can no longer be told apart, and the other cases of the table of part 2 that name this text | `The document changed and this passage can no longer be found for sure. Your text is kept.` |
| The thread was removed | `This thread was removed. Your reply was not sent.` |

### 7. Documents and requirements

- **`docs/user/review-comments.md`**: the paragraph that starts "A new comment is also refused" and tells the reader to copy the text by hand is replaced by the new behaviour. The kept text (thread removed, comments hidden, page reloaded) is added, and so are the two actions still refused when the document changed meanwhile.
- **`docs/copilot-canvas.md`** and the two identical copies of `references/copilot-canvas.md` (`skills/review/`, `skills/writing-for-markdown-okf-schema-studio/`): the conflict rule.
- **`.agents/glossary/common.md`**: the term chosen for the text that waits.
- **`CHANGELOG.md`**, under "Unreleased".
- **StRS-MDOKFSTUDIO-REVIEW-002** (approved). One sentence is replaced and one is added right after it, both word for word as the owner approved on 2026-12-23. Old: "A change is also refused while a Markdown edit is open, when the document changed meanwhile and for a file that is read-only in VS Code." New:

  > A change is also refused while a Markdown edit is open and for a file that is read-only in VS Code. When the document changed meanwhile, the change is kept if its passage or thread is still found without doubt; otherwise it is refused, and the reviewer can select a passage again with the typed text.

  Added right after it:

  > Moving the target of a comment, and a reply in a thread written as chips, are still refused when the document changed meanwhile.

  Nothing else in its text changes. `approved_by` and `approved_at` are updated, and the pull request lists it under "Approved requirements changed".
- **StRS-MDOKFSTUDIO-DELIV-006** (proposed): the canvas constraint, the diagram and path S2 say that an edit is applied again when it can be.
- **SwRS to update** (all proposed): SwRS-MDOKFSTUDIO-REVIEW-013, 015, 017, 018, 027, 038, 048, 049, 050 and 069; SwRS-MDOKFSTUDIO-DELIV-044 and 045; SwRS-MDOKFSTUDIO-TRUST-016.
  - REVIEW-049, S5: the warning of the entry left in the comments file gives a plain reason.
  - TRUST-016, S7: an unexpected error no longer answers with the message of the error, and the fields of `previewCommentResult` gain the one that says "conflict".
- **New SwRS**, created with `okfreq new … --lifecycle proposed`: following a passage, and keeping a typed text (page reload included).
- `@implements_req` and `@tests_req` markers, `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.

## Decisions

From `02-answers.md`:

1. **Repeated passage** (Q1, A): follow it when the outside changes did not touch it, even if the same text exists elsewhere; refuse on any doubt.
2. **Draft after a conflict** (Q2, A): "Select again", mock 01 variant A.
3. **P3 item on messages and lost drafts** (Q3, A): folded whole into this change.
4. **Canvas** (Q4, B): in this change too; it reads the file again and applies the writer's comment by itself.
5. **What the canvas applies again** (Q5, B): every edit, not only comments.
6. **Thread removed during a reply** (Q6, A): the popover stays and offers "Select again", mock 02 variant A.
7. **Comments hidden with a typed text** (Q7, A): the text is kept and comes back, for a new comment as for a reply.
8. **Approved use case** (Q8, A): the replaced sentence of part 7, word for word.
9. **Grilled enough** (Q9, A): yes, P3 item included.
10. **Defaults not contested**: one rule for text, block, code and picture; both replies kept in the canvas; today's pause and draft when the edit cannot be applied without doubt.

Answered by the owner on 2026-12-23, after the spec critic:

11. **Page reload while a text is typed** (Q10, A): the box opens again with the text, on its passage; when the passage changed, it offers "Select again". This covers a typed reply in a popover and the refresh of the resources in the canvas.
12. **Another line of the same code block changed** (Q11, A): the comment is accepted when its passage is still found without doubt, as for text.
13. **Approved use case, second sentence** (Q12, A): the added sentence of part 7, word for word, right after the one of Q8.

Settled by the Griller on 2026-12-23 and told to the owner:

14. **Preview that moves to another document**: a waiting text belongs to its document and comes back only there.
15. **Doubtful passage**: it has its own message, the second alert text of part 6.
16. **Refusals that offer "Select again"**: every refusal of a new comment caused by the document's content.

Destination: batch-16. Short name: `concurrent-comments`.

## Out of scope

- Moving the grips of an existing comment, apart from the start of its failure message.
- Any screen to merge two versions by hand.
- A file that changed on disk before VS Code reloaded it: VS Code keeps reporting that conflict itself at save time.
- Threads written as chips in the source (SwRS-MDOKFSTUDIO-REVIEW-031, `inlineThread.ts`): a reply there is still refused when the document changed meanwhile (Q12).
- Comments on an element of a diagram: the diagram target of the pending item `2-backlog/P2/comments-on-an-element-of-a-diagram` follows the rule of part 1 in whichever of the two changes lands second.

## Evidence

Each new test fails on the previous code. An existing assertion that changes (the "The comment was not saved:" prefix, the reason of a refused create) is named in the pull request with its reason. The twin passage that is refused when the host has no old text stays refused, now in the conflict state.

**Following the passage** (unit tests of the new module, then `test/session/`):

| Case | Result |
| --- | --- |
| A reply added to another thread, above or below | Saved, both kept |
| Lines added above; section moved as a whole | Saved at the new place |
| One "Yes" cell among ten, rows with unique text, change elsewhere | Saved on the right cell |
| Identical rows, one added or removed, no unique line between | Refused |
| Another word of the same paragraph changed | Saved |
| Passage changed, removed, or removed and written elsewhere | Refused |
| Two outside changes, one on each side of the passage | Saved |
| Whole block, code passage and picture: moved, then changed | Saved, then refused |
| Code passage, another line of its block changed, or a line added above it in the block | Saved on the same passage, at its new positions |
| Code passage, another line of its block changed, and the passage can no longer be told apart from a twin in the block | Refused |
| Target of a comment moved, or a reply in a thread written as chips, when the document changed meanwhile | Refused with today's message |
| Change between the plan and the write, for each action | Done on the new text; refused when changes never stop |
| Each row of the table "When" of part 2 | Refused; the answer says "conflict" and carries the text of its row |
| Several changes while a box is open, then while it is hidden | Still followed; one old text held per open or kept box |

After each refusal, the document is the same byte for byte. After each success, one undo removes the comment only.

**Typed text** (`test/page/modules/`): Select again, then a box opened by each of the four ways; Cancel before and after the fold; two waiting texts; a waiting text while the preview shows another document, then its own again; a page reload with a box open (passage unchanged, moved, changed; frames on a picture), with a typed reply (thread present, thread gone), with a box in the conflict state, with a waiting text, with a hidden text, with an empty editor, and between Save and its answer; thread removed, then back; comments file deleted; shortcut over a typed reply; comments hidden and shown by the button and by the setting, for a box and a popover; an answer received while hidden.

**Messages** (`test/session/`): each action with a denied, a busy and an unknown error; a denied picture or document, whose reason does not name the comments file; the entry left in the comments file. No warning or alert holds an error code or a path, and the log holds the raw error.

**Canvas** (`test/node-services/copilotCanvas.test.ts`, `test/embed/copilotCanvas.test.ts`):

- a comment, a ticked task and a block edit saved just after Copilot wrote elsewhere: both changes are in the file;
- a second edit right after, before the screen refreshes: Copilot's change is still there;
- both replies to one thread are kept, with one notification;
- same line changed: draft, pause, file untouched. The existing conflict test keeps its assertions;
- a competing save during the second attempt; a file changed too often; an unknown starting text;
- a comment box open during a refresh by `setText`, and a Save pressed at that moment;
- a comment box, then a typed reply, open during a refresh of the resources, alone and together with a new text of the document: each opens again with its text.

**By host:**

| Host | Situation | Proof |
| --- | --- | --- |
| VS Code | Another program writes the file on disk | Real window, `test/integration/commentWrite.test.ts` or a new file beside it: the reported sequence, then the real conflict and Select again. The test records the changes VS Code reports for the reload |
| VS Code | Refresh is pressed while a comment, then a reply, is typed | Real window, same place: the box, then the popover, opens again with its text |
| VS Code | The comments file is read-only | Real window, same place: deleting a thread of that file gives `Could not delete the thread: the comments file is read-only` |
| Embedded Studio | The application calls `setText` | `test/host-web/` |
| Copilot canvas | Copilot's reply arrives while the box is open | Chromium, `test/embed/copilotCanvas.test.ts` |
| Copilot canvas | Copilot writes just before the save | The canvas tests above |

For the read-only case, the test makes sure the write really fails: `writeAtomically` writes a temporary file and renames it onto the comments file, so on Linux a read-only file in a writable folder is replaced without an error. The folder is then made read-only too, and its rights are restored after the test.

A pull request does not run the real VS Code jobs. They are run on the branch with `gh workflow run ci.yml --ref <branch> -f heavy=true`, and the run is linked.

**Look.** Screenshots of the refused box, the box opened again and the popover without its thread, in VS Code dark colours, are compared with the two mocks: order of the elements, buttons, place of the alert. No image shows a user name or a home folder.

**Speed.** Time of Save on the 2 MB document with many threads, before and after, with and without an outside change while the box is open.

**Gate.** `just preflight` passes.

## Questions for the Chief of Staff

None.
