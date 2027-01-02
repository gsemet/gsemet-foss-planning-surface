# A new comment never breaks the thread written before it

Short name: `orphan-thread`. Destination: running batch batch-16. Priority: P1.

## Goal

A reader comments one passage, then a passage in the next block. Both threads keep working: they stay under their passages, and Reply, Resolve and Delete work on both.

Today the second comment breaks the first. The first thread moves to "Orphaned comments" with "the thread block is not valid", and its actions answer "Fix the thread block in the Markdown source first.". A document already damaged this way becomes usable again when it is opened, with no message lost and nothing written to the file just because it was read.

## Reproduction

Reproduced on `main` at `66d7ea18` by running the source of `src/core/comments/` on this document, with LF and with CRLF:

```markdown
# Review

- [ ] Check this updated item

> Quoted words here.

Last paragraph.
```

1. Comment `Check`: the thread is valid.
2. Comment `Quoted`: the first thread becomes "the thread block is not valid"; the second is valid.
3. Comment `Last`: the first two threads are now both invalid.

After step 2 the source holds:

```markdown
</comment>
--><!-- COMMENT:<second id>:start -->

> Quoted<!-- COMMENT:<second id>:end --> words here.
```

| Second passage, at the start of the block right after a thread block | First thread today |
|---|---|
| Paragraph, first list item, quote, first line of a note with no title | broken |
| ATX heading, first cell of a table, code block | stays valid |

The edit and the reply between the two comments in the original report are not needed to reproduce it.

### Cause

Three points in `src/core/comments/` add up:

- `inlinePlaces()` in `inFilePlacement.ts` puts a start marker for a passage that opens a line at the end of the last non-blank line before it. That line can be the closing `-->` of a thread block.
- `planNewThread()` in the same file accepts the result when the new thread is good and the number of threads is right. It never looks at the other threads.
- `walk()` in `inFileSource.ts` reads a thread block as top level only when the comment is alone in its HTML node. Two comments on one line share one node, so `readThreads()` in `inFileThreads.ts` calls the block not valid and `editableThread()` refuses every action.

The Studio canvas and the VS Code extension share this code, so one correction serves both.

## What changes

### 1. Where a new marker goes (`inFilePlacement.ts`)

- A comment marker is never written on a line that holds a line of a thread block, its closing `-->` included. This holds wherever the placement uses "the line before", also when it climbs out of a quote, a list or a directive.
- When the line before is such a line, the start marker goes on a line of its own before the block, the place already used at the start of a document and after a fenced code block.
- The highlight is still on the selected passage, the rendered page is unchanged, and the document keeps its line endings.

### 2. Every other thread is preserved (`inFilePlacement.ts` and its callers)

- Before a placement is accepted, the threads read before and after it are compared. For every thread other than the one created or moved, these are the same: its block text, its messages and their ids, its order among the threads, the text between its markers, its resolved state, and its orphan reason, if it has one. Offsets may shift.
- A placement that changes any of them is not used and the next one is tried. When none is left, the answer is the existing "The comment cannot be placed here." and nothing is written.
- The check covers every path that places a thread or its markers: creating a comment (text, image, block), moving a thread's markers in the text, and moving threads from the comments file into the document.
- A malformed, duplicate or orphaned block already in the document is left as it is: not rewritten, not removed, not damaged further, and it does not by itself prevent a new comment elsewhere.

### 3. Documents already damaged (`inFileSource.ts`, `inFileThreads.ts`)

- A thread block that shares its line with a following comment marker (`--><!-- COMMENT:<id>:start -->`) is read as a valid block when its HTML node is at the top level of the document and holds HTML comments only. Its thread is back under its passage, or keeps the orphan reason it really has, such as a missing marker.
- Only a real comment opening counts. Text that looks like a marker inside another comment is never read as a thread or a marker.
- Reading changes nothing in the file. Reply and Resolve change only the thread they act on; the neighbouring marker and thread stay valid. No action is required to repair the shared line.
- These stay refused, as today: a malformed message or header, a duplicate id, missing or misordered markers, a comment nested in a comment, visible text in the same HTML node (`--> hello`), a block inside an HTML element, and a block in a quote, a list or a paragraph.

### 4. Deleting (`inFileThreads.ts`)

- Deleting the threads that were created, in any order, gives back the original document with only the reader's own text edits. No blank line is left over.
- This also holds for a damaged document. Today, deleting the first thread and then the second leaves one extra blank line before the quote; the other order restores the document.
- It holds for the marker on a line of its own too. A placement whose marker line is followed by a blank line leaves one extra blank line on deletion today, so that form is either avoided or cleaned up.
- Deleting one thread never changes another one.

### 5. Requirements, documentation and skill

- `SwRS-MDOKFSTUDIO-REVIEW-046`: the S1 row on a passage that starts at the first character of a line says that a thread block's line is never used and that the marker then has its own line. A scenario or row states that every other thread is preserved, with the list of section 2.
- `SwRS-MDOKFSTUDIO-REVIEW-045`: reading accepts a thread block that shares its line with other comments in a top-level node of comments only. The S5 refusals keep their rows, and gain the shapes of section 3 they do not name yet.
- `SwRS-MDOKFSTUDIO-REVIEW-048`: the restored document of section 4, if its present text does not already say it.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md`.
- `docs/user/review-comments.md`: the paragraph on where markers go adds "after a comment thread" to the cases where the start marker has a line of its own.
- The writing skill `skills/writing-for-markdown-okf-schema-studio/`: the same rule where it explains the place of a start marker, with an example of two threads in a row.

## What does not change

- The safety guards: an unreadable block is still never rewritten, and the messages "the thread block is not valid", "Fix the thread block in the Markdown source first." and "The comment cannot be placed here." keep their text.
- The placements that work today: headings, table cells, code blocks, passages in the middle of a line, and passages whose line before is ordinary text.
- The format of a thread block and of its markers.
- The rendered page.

## Out of scope

- Removing guards to make the actions available, or deleting a damaged thread silently.
- Any change to the reporter's own document.
- How rich a notification of a new or answered comment is.
- Publishing the experimental correction. The Coder starts from the cause and the criteria here, not from the uncommitted branch `az02065-irn77543-corriger-les-fils-orphelins`, which is not in this repository. The Coder may read it if it is found.

## Evidence

Each new test fails on the code before the change. Tests run the real modules of the head under test, and a test that guards a shipped file (documentation, skill) reads that file, not a copy.

1. **Reproduction**: the document above, three comments in a row, with an edit of `this item` to `this updated item` and a reply between the first and the second. After each step every thread is valid and under its passage. LF and CRLF.
2. **Placement**: the second passage opens a paragraph, a list item, a checklist item, a quote and an untitled note, each right after a thread block. No marker shares a line with a thread block, and the page and the highlight are as expected.
3. **Preservation**: creating a thread, moving a thread's markers and moving threads from the comments file, in a document that also holds a resolved thread, an orphan, a malformed block and a duplicate. Everything listed in section 2 is the same before and after for the other threads.
4. **Resolution**: resolving, or replying to, the first thread before creating the second leaves both valid, and the first keeps its state.
5. **Recovery**: a document with one shared line and one with two in a row. All threads read as valid, the text is not changed by reading, and Reply, Resolve and Delete work on each with no message lost.
6. **Refusals**: each shape listed as refused in section 3 stays refused, and an action on it writes nothing.
7. **Deletion**: every order of deletion for two threads, in a new document and in a damaged one, gives back the original text byte for byte, apart from the intentional edit.
8. **Session level**: the reply, resolve and delete actions on a recovered thread through the document session (`test/session/documentComments.requirements.test.ts`), and saving such a document does not break it (`commentRepairOnSave`).
9. **Real window, blocking**: before the pull request is handed back, the reproduction is played in an actual Studio window at the head under test: comment, edit, reply, comment the next block, then reply, resolve and delete on the first thread; then a damaged document is opened and its first thread answered. The hand-back names the kind of window and the commit, with pictures that show neither the username nor the home folder. A simulated page does not replace it. If it cannot run, the CR is not handed back as done.
10. `just preflight` passes.

## Watch for

- `nested-first-word` also changes `inlinePlaces()` and the S1 table of `SwRS-MDOKFSTUDIO-REVIEW-046`. Whichever comes second rebases on the first and keeps both rules.
- `inFilePlacement.ts` is at 670 lines, under a limit of 800.

## Questions for the Chief of Staff

1. **Which real window is the blocking check?** The report comes from the canvas in GitHub Copilot App; the intent accepts a canvas or an extension window. Recommendation: a VS Code extension window is enough, because both use the same code and the canvas has so far been checked only on macOS. The canvas is added if the machine can open it.
2. **Does the CFM specification follow?** `docs/cfm/0.1/index.md` says that when a passage opens a line, "the start marker goes at the end of the line before". It does not name the exception for a thread block, nor the ones that already exist (start of the document, after a code block). A changed rule needs a new version if 0.1 was already published; a clearer sentence keeps it. Recommendation: one clarifying sentence in 0.1 with these exceptions, no new version, since no example's result changes. The tolerant reading of damaged documents stays out of it, as a Studio recovery and not a form to write.
