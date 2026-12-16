> **Do not merge yet.** The owner's review of the approved StRS this pull request changes (StRS-REVIEW-001, 002, 004 and 005, listed under "Approved requirements changed") is pending. Merge only after that review.

## Summary

The requirements of the scope `review` (comment threads, TODO notes, change bars, diffs, picture frames) are reworded under the requirements guidelines: a short third-person title, one statement with one SHALL and "Markdown OKF Studio" as its subject, a third-person user need, typed scenarios, and implementation details in the Verification notes. Four SwRS that carried two or three behaviours are split: SwRS-REVIEW-007 into three, 015, 053 and 054 into two each. Nothing the extension or the review skill does changes.

## Deliverables

- All 8 StRS and 76 SwRS of `review` reworded. The wording check reports zero warnings in the scope; for the whole bundle it went from 269 to 145 warnings, and the other scopes' counts did not change.
- Four splits (the original keeps its id, the two parts `relates_to` each other both ways; ids are the current `review` ids):

  | Original | New SwRS | Scenarios that moved |
  | --- | --- | --- |
  | SwRS-REVIEW-007 | 077, 078 | 007#S5, S6 become 077#S1, S2; 007#S7, S8 become 078#S1, S2 |
  | SwRS-REVIEW-015 | 079 | 015#S3, S4, S6 become 079#S1, S2, S3 |
  | SwRS-REVIEW-053 | 080 | 053#S3, S4, S5 become 080#S1, S2, S3 |
  | SwRS-REVIEW-054 | 081 | one new scenario 081#S1 (the skill chooses a wait), cut from 054#S1 |

  The other SwRS read for a split (including 003, 005, 006, 009, 013, 017, 074) are one behaviour each: their extra clauses became scenarios or Verification notes.
- The performance "Rationale" of SwRS-REVIEW-051 (maximum times on a large document) is whole in its Verification notes; its scenarios S1 and S2 and their "at most <n> ms" figures are unchanged, and `perfKpi.test.ts` passes untouched.
- The skill, comment-command and watcher requirements (StRS-REVIEW-008, SwRS-REVIEW-052 to 054, 080, 081) take "Markdown OKF Studio" as subject, with the skill, command or watcher named in the rest of the sentence.
- `test/build/test_check_requirement_wording.py`: the four former imperative titles are checked as prepared texts, since the shipped bundle no longer holds them; the shipped bundle still expects StRS-EMBED-001.
- Four approved StRS (REVIEW-001, 002, 004, 005) are reworded with their meaning kept, and listed under "Approved requirements changed", with old and new text, for the owner's review before the merge.

## Changes

- `requirements/tiers/strs/review/`, `requirements/tiers/swrs/review/` (five new SwRS: 077 to 081), generated indexes and Links, one dated entry in `requirements/tiers/log.md`.
- Marker lines, comments and test titles that cite a split id in `src/`, `test/` and `skills/review/`; one `@implements_req` is added for each of 079, 080 and 081, and `scripts/marker-baseline.json` is unchanged.
- No behaviour, setting, UI or test assertion changes.

## Impacts

No behaviour change and no visual change.

## Blast radius

Grade: **1**. Requirement texts and marker comments only; a plain `git revert` restores the previous state.

## Approved requirements changed

StRS-REVIEW-001, 002, 004 and 005 are approved. They are reworded under the guidelines with their meaning kept; no scenario, criterion or Main path state was added, removed or changed, and every clause cut from a statement stays in the same StRS under "Rationale and constraints". `approved_by` and `approved_at` are set again for the date of the change, on the agreement recorded for the rewrite of the requirement texts. The owner's review is requested before the merge.

#### StRS-REVIEW-001

| | Old | New |
| --- | --- | --- |
| Title | A reviewer reads review threads on the text, and unplaceable ones are kept | A reviewer reads review threads on their text and keeps orphaned ones |
| Description | When a document holds review threads in its Markdown (or, read-only, in a comments file next to it), the Studio SHALL highlight each thread's marked passage in the preview, open the thread when the reviewer selects the highlight, and list a thread whose markers are missing, duplicated or out of order among the orphaned comments with its reason, keeping it in the document. | When a document holds review threads in its Markdown or, read-only, in a comments file, Markdown OKF Studio SHALL highlight each thread's passage, open the thread when the reviewer selects the highlight, and list a thread with missing, duplicated or misordered markers among the orphaned comments, keeping it in the document. |
| User need | As a reviewer, I see where each discussion sits in the document and read it where it applies, I prefer a thread listed as orphaned over a thread attached to the wrong text, and I trust that a damaged comments file is never shown half and never lost by a later comment. | A reviewer needs to see where each discussion sits in the document and read it where it applies, to prefer a thread listed as orphaned over one attached to the wrong text, and to trust that a damaged comments file is never shown half and never lost by a later comment, so that every discussion stays with the text it is about. |

#### StRS-REVIEW-002

| | Old | New |
| --- | --- | --- |
| Title | A reviewer comments, replies, resolves and deletes, and no comment is lost | A reviewer comments, replies, resolves and deletes, losing no comment |
| Description | When a reviewer selects text or draws frames on an image in the preview and saves a comment, or replies to, resolves, reopens or deletes a thread, or moves its target, the Studio SHALL write that change into the open document, as hidden markers and a hidden thread block, in one undo step under the name of its author, left for the reviewer or autosave to save, create no comments file, move a thread read from one into the document on its first action, keep every change made in quick succession, and, when a change cannot be saved, keep the typed text on screen and tell the reviewer why. | When a reviewer saves a comment on text or image frames, or replies to, resolves, reopens, deletes or retargets a thread, Markdown OKF Studio SHALL write that change into the open document as one undo step, keep every change made in quick succession, and keep the typed text and tell why when a change cannot be saved. |
| User need | As a reviewer, I attach a comment to the exact words I am talking about, answer a discussion and close it or remove it from the thread itself, see my name on my comments without extra work, and never lose a long comment because the file could not be written or because another one was saved at the same moment. | A reviewer needs to attach a comment to the exact words being discussed, to answer a discussion and close it or remove it from the thread itself, to see their name on their comments without extra work, and never to lose a long comment because the file could not be written or because another one was saved at the same moment, so that a review conversation never costs a comment. |

#### StRS-REVIEW-004

| | Old | New |
| --- | --- | --- |
| Title | A writer sees HTML comments and TODO notes as chips and toggles them | A writer sees HTML comments and TODO notes as chips and toggles them |
| Description | When a document holds an HTML comment or the word TODO, the Studio SHALL show it as a small chip that opens into a box with the comment text, let the writer hide the gray comment chips while the TODO chips stay, turn review threads off entirely with the preview.showComments setting (nothing shown, nothing created, the document and the comments file untouched), and toggle a TODO comment around the current or selected lines from the edition palette or the slash menu in a block editor. | When a document holds an HTML comment or the word TODO, Markdown OKF Studio SHALL show it as a chip that opens into a box with the comment text, let the writer hide the gray comment chips while the TODO chips stay, turn review threads off with a setting, and toggle a TODO comment around the current or selected lines. |
| User need | As a writer, I see the notes left in the source without opening the source, I read the clean text when I do not need the notes, and I mark a line as a to-do and unmark it without typing the comment markers. | A writer needs to see the notes left in the source without opening the source, to read the clean text when the notes are not needed, and to mark a line as a to-do and unmark it without typing the comment markers, so that notes stay visible and the text stays clean. |

#### StRS-REVIEW-005

| | Old | New |
| --- | --- | --- |
| Title | A writer keeps a discussion in the Markdown source and answers it from the preview | A writer keeps a discussion in the source and answers it on the page |
| Description | The Studio SHALL insert a thread in the COMMENT format around the block when a writer presses Thread in a block editor, show an existing inline thread comment as a thread chip that opens into its messages and lets the writer reply to it or delete it, and refuse a reply or a deletion while an edit is open, telling the writer to save or cancel the edit first. | When a writer presses Thread in a block editor, Markdown OKF Studio SHALL insert a thread around the block, show an existing inline thread comment as a chip that opens into its messages with Reply and Delete, and refuse a reply or a deletion while an edit is open, telling the writer to save or cancel first. |
| User need | As a writer, I keep a discussion in the file itself and answer it where I read it, and I never have a thread change collide with the text I am typing. | A writer needs to keep a discussion in the file itself and answer it where it is read, and never to have a thread change collide with the text being typed, so that a discussion stays with its document. |

## Decisions listed

- **Read for a split:** every SwRS with no SHALL or more than one, plus 009 and 074, were read. Split: 007 (words marked in a changed card and changed blocks found from line hunks: two code units, two tests), 015 (the per-file write queue is a distinct rule from the refusals), 053 (the list with a code or picture target), 054 (the skill tells which wait to use). One behaviour, clauses made scenarios or Verification notes: 003, 005, 006, 009, 013, 017, 027, 031, 032, 033, 035, 038, 052, 062, 063, 074, 076 and the malformed-message requirements.
- **Uncovered scenarios:** none. The new scenarios 077 to 081 carry the moved tests; 081#S1 is checked by the skill test that waits by the agent's tools.
- **Meaning corrected:** the marker `007#S2` of one test in `wordDiff.test.ts` named the wrong scenario; it now cites 077#S1 (the changed words). In SwRS-REVIEW-079 S1, a create-refusal row already covered by SwRS-REVIEW-015 is not repeated. No StRS meaning changed.
- **Known issues:** kept as they were in SwRS-REVIEW-043, 044 and 076; none added or removed.
- **Requirements in the wrong scope** (left in place): SwRS-REVIEW-051 (the time the preview takes) seems to belong to `preview`; SwRS-REVIEW-052, 053 and 054 (the watcher, the comment command, the review skill) fit `delivery` but serve the review need, so they stay.
- **Wording test:** at the base the test expected `title-imperative` warnings for the four former titles on the shipped bundle. They are now checked as prepared texts; the shipped bundle still expects StRS-EMBED-001.

## Evidence

- Wording check, `uv run --no-sync --group requirements python scripts/check_requirement_wording.py requirements`, at `9704551` (carried from `6dea2b4`): exit 0, 145 warnings, none under the `review` folders. At the base `7531b8a`: 269 warnings, 124 in `review` (39 description-length, 5 implementation-detail, 33 one-shall, 4 title-imperative, 43 title-length). The other scopes keep the same count per rule.
- Markers: `okfreq trace requirements --json` at the base and the head differ only for SwRS-REVIEW-007, 015, 053, 054 and the new 077 to 081 (24 markers moved, plus one `@implements_req` added for each of 079, 080 and 081); `just check-markers` passes with `scripts/marker-baseline.json` unchanged; `okfreq validate --check-links` passes.
- Outside `requirements/`, the diff holds only marker lines, one comment, and the change to the wording test.

<details>
<summary>Old and new titles of every requirement of the scope</summary>

| Id | Old title | New title |
| --- | --- | --- |
| StRS-REVIEW-001 | A reviewer reads review threads on the text, and unplaceable ones are kept | A reviewer reads review threads on their text and keeps orphaned ones |
| StRS-REVIEW-002 | A reviewer comments, replies, resolves and deletes, and no comment is lost | A reviewer comments, replies, resolves and deletes, losing no comment |
| StRS-REVIEW-003 | Review threads follow edits and renames of the document | Review threads follow edits and renames of the document |
| StRS-REVIEW-004 | A writer sees HTML comments and TODO notes as chips and toggles them | A writer sees HTML comments and TODO notes as chips and toggles them |
| StRS-REVIEW-005 | A writer keeps a discussion in the Markdown source and answers it from the preview | A writer keeps a discussion in the source and answers it on the page |
| StRS-REVIEW-006 | A writer sees which blocks changed since the last commit | A writer sees which blocks changed since the last commit |
| StRS-REVIEW-007 | A writer compares each changed block with its last-commit version side by side | A writer compares each changed block with its last commit side by side |
| StRS-REVIEW-008 | A writer reviews a Markdown document with an agent through its comments | A writer reviews a Markdown document with an agent via its comments |
| SwRS-REVIEW-001 | The review comments file next to a document holds its threads as data | The comments file next to a document holds its threads as data |
| SwRS-REVIEW-002 | Comment thread text stays readable on every theme | Comment thread text stays readable on every theme |
| SwRS-REVIEW-003 | Edit mode titles an open comment with its literal tag | Edit mode titles an open comment with its literal tag |
| SwRS-REVIEW-004 | A review comments file with any problem or over its limits is ignored with one warning | A comments file with any problem or over its limits is ignored once |
| SwRS-REVIEW-005 | The host posts the baseline rendering while the side-by-side diff is on and takes only a well-formed switch message | The host posts the baseline rendering while the diff is on |
| SwRS-REVIEW-006 | The Side-by-side button switches the diff and is disabled in edit mode | The Side-by-side button switches the diff and is off in edit mode |
| SwRS-REVIEW-007 | A changed block shows as a side-by-side diff with its word marks, cut by line hunks, and a malformed baseline message is dropped | A changed block shows as a card against its last-commit block |
| SwRS-REVIEW-008 | The host posts the review threads of the document and of its comments file and follows their changes | The host posts the review threads of the document and of its file |
| SwRS-REVIEW-009 | The quote of a thread is highlighted once in its block, also over a line break of the source | The quote of a thread is highlighted once in its block |
| SwRS-REVIEW-010 | A highlight, badge or orphan entry opens the thread popover | A highlight, badge or orphan entry opens the thread popover |
| SwRS-REVIEW-011 | Threads that cannot be placed are listed in the Orphaned comments box | Threads that cannot be placed are listed in the Orphaned comments box |
| SwRS-REVIEW-012 | Selected body text offers a Comment button and a keyboard shortcut | Selected body text offers a Comment button and a keyboard shortcut |
| SwRS-REVIEW-013 | A comment editor sends its text on Save or Cmd+Enter and keeps it until the host accepts it | A comment editor sends its text on Save and keeps it until accepted |
| SwRS-REVIEW-014 | A new comment carries the selected passage as the page reads it | A new comment carries the selected passage as the page reads it |
| SwRS-REVIEW-015 | The host writes a new comment into the document, runs changes of the comments file one after another and drops a malformed create message | The host writes a new comment into the document |
| SwRS-REVIEW-016 | A comment carries the configured, Git or system author name | A comment carries the configured, Git or system author name |
| SwRS-REVIEW-017 | Reply, resolve, reopen and delete of a comments-file thread change that thread only, and a malformed message changes nothing | A reply, resolve or delete of a comments-file thread changes it only |
| SwRS-REVIEW-018 | Resolve, Reopen and a confirmed Delete wait for the host, one action at a time | Resolve, Reopen and a confirmed Delete wait for the host |
| SwRS-REVIEW-019 | Edits move the stored lines of a thread in memory and write nothing to its file | Edits move the stored lines of a thread in memory only |
| SwRS-REVIEW-020 | A thread follows its quote in the plain text, narrowed by its context, or is orphaned and keeps its lines | A thread follows its quote in the plain text or is orphaned |
| SwRS-REVIEW-021 | A slightly changed quote is followed by a bounded fuzzy search | A slightly changed quote is followed by a bounded fuzzy search |
| SwRS-REVIEW-022 | A comments file is never written when the document is saved | A comments file is never written when the document is saved |
| SwRS-REVIEW-023 | A renamed document takes its review comments file along | A renamed document takes its comments file along |
| SwRS-REVIEW-024 | HTML comments show as gray chips carried as data | HTML comments show as gray chips carried as data |
| SwRS-REVIEW-025 | TODO words and TODO comments show as green chips | TODO words and TODO comments show as green chips |
| SwRS-REVIEW-026 | A click or Enter on a chip toggles its comment box | A click or Enter on a chip toggles its comment box |
| SwRS-REVIEW-027 | The showComments setting and the Comments button hide and show every review mark, and a message of another render changes nothing | The Comments button and its setting hide and show every review mark |
| SwRS-REVIEW-028 | The TODO action wraps or unwraps the touched lines in TODO comments | The TODO action wraps or unwraps the touched lines in TODO comments |
| SwRS-REVIEW-029 | An inline THREAD comment shows as a thread chip with its messages | An inline thread comment shows as a thread chip with its messages |
| SwRS-REVIEW-030 | An open inline thread offers Reply and Delete thread | An open inline thread offers Reply and Delete thread |
| SwRS-REVIEW-031 | The host appends a valid reply inside the thread comment under the author | The host appends a valid reply inside the thread comment |
| SwRS-REVIEW-032 | Deleting an inline thread removes whole lines, and a malformed delete message changes nothing | Deleting an inline thread removes whole lines |
| SwRS-REVIEW-033 | The host posts the lines that differ from the last commit, read from Git for small files | The host posts the lines that differ from the last commit |
| SwRS-REVIEW-034 | Changed blocks get a thin change bar that moves nothing, and malformed ranges are ignored | Changed blocks get a thin change bar that moves nothing |
| SwRS-REVIEW-035 | The Diff button and the showIncomingChanges setting hide the change bars | The Diff button and its setting hide and show the change bars |
| SwRS-REVIEW-036 | Changed or added front matter fields get their own change bar | Changed or added front matter fields get their own change bar |
| SwRS-REVIEW-037 | The comment editors stay inside the window and follow their text | The comment editors stay inside the window and follow their text |
| SwRS-REVIEW-038 | Escape or a press outside closes a comment editor and asks before dropping a draft | Escape or a press outside closes an editor and guards a draft |
| SwRS-REVIEW-039 | An orphaned thread whose quote returns is placed again | An orphaned thread whose quote returns is placed again |
| SwRS-REVIEW-040 | A change bar shows the changed lines in a tooltip while the pointer is over it | A change bar shows its changed lines in a tooltip |
| SwRS-REVIEW-041 | A span of removed lines gets a red marker with a tooltip between the blocks around it | A span of removed lines gets a red marker with a tooltip |
| SwRS-REVIEW-042 | A click on a change bar or removed-lines marker opens the side-by-side diff of that block only | A click on a change bar or marker opens the diff of that block only |
| SwRS-REVIEW-043 | Saving one comment restyles few elements of a large document | Saving one comment restyles few elements of a large document |
| SwRS-REVIEW-044 | A posted thread list changes only the elements of the threads that differ | A posted thread list changes only the elements that differ |
| SwRS-REVIEW-045 | Review threads in a Markdown source are read from markers and a thread block | Review threads of a Markdown source are markers and a thread block |
| SwRS-REVIEW-046 | A new thread is written around its passage without changing the rendered page | A new thread is written around its passage without changing the page |
| SwRS-REVIEW-047 | A thread of the document is posted anchored or orphaned with its reason | A document thread is posted anchored or orphaned with its reason |
| SwRS-REVIEW-048 | A comment action edits the open document as one undo step and writes no file | A comment action edits the open document as one undo step |
| SwRS-REVIEW-049 | A thread of a comments file moves into the document on its first reply or state change | A comments-file thread moves into the document on its first action |
| SwRS-REVIEW-050 | With review comments turned off no review comment is created or changed | With review comments off, no review comment is created or changed |
| SwRS-REVIEW-051 | Selection and comment creation on a large document stay under their maximums | Selection and comment creation on a large document stay in budget |
| SwRS-REVIEW-052 | The watcher reports a quiet change with its diff against what it last reported | The watcher reports a quiet change with its diff |
| SwRS-REVIEW-053 | The comment CLI lists a thread with its code or picture target and replies in the format Studio reads, leaving it open | The comment CLI replies in the format Studio reads |
| SwRS-REVIEW-054 | The review skill declares its two forms and stays self-contained | The review skill declares its two forms and stays self-contained |
| SwRS-REVIEW-055 | A start marker written before a heading is moved after its # marks when the document is saved | A start marker before a heading moves after its marks on save |
| SwRS-REVIEW-056 | A document with no comparison with its last commit says so while the side-by-side diff is on | A document with no last-commit comparison says so in the diff |
| SwRS-REVIEW-057 | A thread block targets a passage of a code block with a target element | A thread block targets a passage of a code block |
| SwRS-REVIEW-058 | A code target is found again at its stored start, else at the nearest occurrence | A code target is found at its stored start, else at the nearest copy |
| SwRS-REVIEW-059 | The passage of a code target is highlighted and opens its thread | The passage of a code target is highlighted and opens its thread |
| SwRS-REVIEW-060 | A thread whose code target is not found badges its code block and says so | A thread whose code target is not found badges its code block |
| SwRS-REVIEW-061 | Grips at both ends of a code target's highlight drag its ends | Grips at both ends of a code target's highlight drag its ends |
| SwRS-REVIEW-062 | Set target gives a thread the selected code passage | Set target gives a thread the selected code passage |
| SwRS-REVIEW-063 | A retarget message is validated and handled whatever revision it names | A retarget message is validated and handled whatever revision it names |
| SwRS-REVIEW-064 | The host writes a new code target into the thread block alone | The host writes a new code target into the thread block alone |
| SwRS-REVIEW-065 | A thread block names the frames of a picture in a target element | A thread block names the frames of a picture in a target element |
| SwRS-REVIEW-066 | Images and inline SVG pictures take frames, diagrams and broken pictures do not | Images and inline SVG take frames, diagrams and broken ones do not |
| SwRS-REVIEW-067 | Frames are stored in the pixels of the picture itself | Frames are stored in the pixels of the picture itself |
| SwRS-REVIEW-068 | A picture target is found by its rank and its address between the markers | A picture target is found by its rank and address between the markers |
| SwRS-REVIEW-069 | A drag on a picture draws frames and saves a comment on them | A drag on a picture draws frames and saves a comment on them |
| SwRS-REVIEW-070 | The frames of a thread are drawn over its picture | The frames of a thread are drawn over its picture |
| SwRS-REVIEW-071 | A framed picture that is no longer there is told, not lost | A framed picture that is no longer there is told, not lost |
| SwRS-REVIEW-072 | Change the frames of an image comment | A reviewer changes the frames of an image comment |
| SwRS-REVIEW-073 | Remove a frame of an image comment | A reviewer removes a frame of an image comment |
| SwRS-REVIEW-074 | Draw frames on an existing thread | A reviewer draws frames on an existing thread |
| SwRS-REVIEW-075 | Write the new image target of a thread | The host writes the new image target of a thread alone |
| SwRS-REVIEW-076 | A comment action whose change is thread-only updates the shown page without a render | A thread-only comment action updates the shown page without a render |
| SwRS-REVIEW-077 | (new) | A changed card marks its removed and added words |
| SwRS-REVIEW-078 | (new) | The changed blocks are found from line hunks between two texts |
| SwRS-REVIEW-079 | (new) | Changes of one comments file run in turn and are written in one step |
| SwRS-REVIEW-080 | (new) | The comment CLI lists threads with their code or picture target |
| SwRS-REVIEW-081 | (new) | The review skill tells the agent which wait to use and when to stop it |

</details>

<details>
<summary>New statements of every requirement of the scope</summary>

- **StRS-REVIEW-001**: When a document holds review threads in its Markdown or, read-only, in a comments file, Markdown OKF Studio SHALL highlight each thread's passage, open the thread when the reviewer selects the highlight, and list a thread with missing, duplicated or misordered markers among the orphaned comments, keeping it in the document.
- **StRS-REVIEW-002**: When a reviewer saves a comment on text or image frames, or replies to, resolves, reopens, deletes or retargets a thread, Markdown OKF Studio SHALL write that change into the open document as one undo step, keep every change made in quick succession, and keep the typed text and tell why when a change cannot be saved.
- **StRS-REVIEW-003**: When the text of a document changes or the document is renamed or moved, Markdown OKF Studio SHALL keep each review thread on its passage, a thread of the document through its markers and a thread of a comments file through its quoted text, and move the comments file along with the document.
- **StRS-REVIEW-004**: When a document holds an HTML comment or the word TODO, Markdown OKF Studio SHALL show it as a chip that opens into a box with the comment text, let the writer hide the gray comment chips while the TODO chips stay, turn review threads off with a setting, and toggle a TODO comment around the current or selected lines.
- **StRS-REVIEW-005**: When a writer presses Thread in a block editor, Markdown OKF Studio SHALL insert a thread around the block, show an existing inline thread comment as a chip that opens into its messages with Reply and Delete, and refuse a reply or a deletion while an edit is open, telling the writer to save or cancel first.
- **StRS-REVIEW-006**: When a file tracked by Git differs from its last commit, Markdown OKF Studio SHALL mark each changed block of the preview with a green bar, and stop showing the bars when the writer hides the changes.
- **StRS-REVIEW-007**: When a writer turns on the side-by-side diff for a Git-tracked file that differs from its last commit, Markdown OKF Studio SHALL show each changed block as a card with the last-commit block on the left and the current block on the right, mark the removed and added words, and show the original blocks again when the diff goes off.
- **StRS-REVIEW-008**: When a writer starts the review skill on Markdown files and saves a comment or a remark in one of them, Markdown OKF Studio SHALL wake the agent with the change, let it answer in the agent chat or, for the inline form, as a reply in the comment thread, and wait again for the next change.
- **SwRS-REVIEW-001**: When a document is shown, Markdown OKF Studio SHALL read the earlier review threads of its comments file, kept next to it, as plain data with only the fields of the format, and write that file back in one stable form when it removes a thread or renames the document in it.
- **SwRS-REVIEW-002**: When a review comment thread is shown in the Dark, White or Cream theme mode, the page SHALL draw its author, date, text, placeholder and button text with a contrast of at least 4.5 to 1 on their surface, without dimming text through opacity.
- **SwRS-REVIEW-003**: While edit mode is on, when the writer opens an HTML comment chip, the page SHALL title the opened block with the literal opening syntax of the comment and treat a comment whose text starts with TODO in any case as a TODO comment.
- **SwRS-REVIEW-004**: When any part of the review comments file of a shown document is not valid or goes over one of its limits, Markdown OKF Studio SHALL read no thread from it, show one warning naming the file and its first problem, and refuse every change to it.
- **SwRS-REVIEW-005**: While the side-by-side diff is on for a tracked file in a trusted workspace, the host SHALL post to the page the text at the last commit rendered like the page content, with its blocks numbered by its lines and the line hunks to the shown text, again whenever the shown text or the commit changes.
- **SwRS-REVIEW-006**: When the reader presses the Side-by-side button, the page SHALL toggle the side-by-side diff, match the button state and label, post the new state to the host and, while edit mode is on, disable the button, show no diff and leave the green change bars as they are.
- **SwRS-REVIEW-007**: While the side-by-side diff is on and a baseline for the current render is held, the page SHALL replace each block changed since the last commit by a card with the rendered last-commit block on the left and the rendered current block on the right, and show the original blocks again when the diff goes off.
- **SwRS-REVIEW-008**: When a document is shown, its text changes, or its comments file is created, changed, deleted or written by the Studio, the host SHALL post the current threads of the document and of the file to the page with their comments, anchors, resolved flags and orphaned verdicts, once for each distinct content.
- **SwRS-REVIEW-009**: When review threads are applied to the page, Markdown OKF Studio SHALL wrap the first occurrence of each thread quote, found inside one text node of the innermost mapped block that covers the anchor line, in one highlight, or badge that block when the quote is not found there.
- **SwRS-REVIEW-010**: When a reader clicks, or presses Enter or Space on, a thread highlight, a thread frame on a picture, a thread badge or an orphaned comments entry while comments are shown, the page SHALL toggle the popover of that thread, which lists every comment as plain text and stays inside the pane.
- **SwRS-REVIEW-011**: When the page cannot place a review thread, the page SHALL list the thread as an entry of an Orphaned comments region placed after the content.
- **SwRS-REVIEW-012**: While review comments are on, when a reader selects text inside mapped body blocks or inside one code block, the page SHALL show a Comment button near the selection and open the comment box for that selection on the comment shortcut.
- **SwRS-REVIEW-013**: When a reader writes a comment in the comment box or a reply in the reply box of a thread popover, the page SHALL send the typed text to the host only on Save, Reply or the send shortcut with a non-blank text, and keep the box and its text until the host answers that the text is saved.
- **SwRS-REVIEW-014**: When a reader saves a comment on a selection, the page SHALL send, for each end of the selection, the source lines of the rendered element that holds it, that element's rendered text and the offset of the end in it, and the lines of the blocks where it cannot read an end this way.
- **SwRS-REVIEW-015**: When the host receives a create message from a preview of a saved document, Markdown OKF Studio SHALL write into the document an unresolved thread holding one comment, with ids and time chosen by the host, where the selection is, refusing with a reason and a warning, and changing nothing, what the document or its limits do not allow.
- **SwRS-REVIEW-016**: When the host stores a comment or a reply, Markdown OKF Studio SHALL use as author the configured name, else the Git user name of the document repository, else the operating system user name, else Anonymous, with control characters replaced by spaces and the name trimmed and cut at 100 characters.
- **SwRS-REVIEW-017**: When the host handles a reply, resolve or delete for a thread that the comments file holds and the document does not, Markdown OKF Studio SHALL move that thread into the document with the reply or the new resolved flag, or remove it from the file for a delete, and change no other thread.
- **SwRS-REVIEW-018**: When a reader presses Resolve or Reopen in a thread popover, or presses Delete and confirms it, the page SHALL send the change to the host, wait for its answer, change the highlight or remove the thread only when the thread is posted again, and run one such action at a time.
- **SwRS-REVIEW-019**: When lines are inserted or removed above a thread of a comments file in an edited document, Markdown OKF Studio SHALL move the stored lines of the thread by the same number of lines in memory, and write nothing to the comments file because of the edit.
- **SwRS-REVIEW-020**: When the quote of a thread of a comments file is no longer in its old lines but occurs in the document at one place, Markdown OKF Studio SHALL move the thread to the lines of that place, and otherwise mark it orphaned, keeping its stored lines and comments.
- **SwRS-REVIEW-021**: When the quote of a thread of a comments file has no exact copy, Markdown OKF Studio SHALL move the thread to the one place that differs from the quote by at most 20 percent of its length and agrees on numbers and negation words, and orphan the thread when there is none or several.
- **SwRS-REVIEW-022**: When the threads of a comments file are shown or their document is saved, Markdown OKF Studio SHALL check their lines against the document text to show them where their quotes are, and never write the comments file because the document was saved.
- **SwRS-REVIEW-023**: When a document is renamed or moved, Markdown OKF Studio SHALL rename its comments file to the new name and set the document name inside it, and leave every comments file where it is, never overwriting one, when the move is not safe.
- **SwRS-REVIEW-024**: When a document holds an HTML comment that is not a tool comment, a thread marker or a thread block, Markdown OKF Studio SHALL write a gray chip labelled comment at its place, with the comment text kept as a text node in a hidden body and never written as HTML.
- **SwRS-REVIEW-025**: When a paragraph holds the word TODO, or an HTML comment starts with it in any case, Markdown OKF Studio SHALL replace the word by a green TODO chip and leave the rest of the sentence unchanged, and leave the word plain in inline code, fenced code, link text, a URL and math.
- **SwRS-REVIEW-026**: When a reader clicks a comment chip, or presses Enter or Space on a focused one, the page SHALL toggle the box that shows the comment text under the line, with the title and shape of its comment kind, and keep which boxes are open for the panel.
- **SwRS-REVIEW-027**: While the setting for review comments or the Comments button is off, the page SHALL hide the gray and thread chips and every review mark, keep the quoted text as plain text that opens no popover and is not in the Tab order, and ignore a message that names another document, revision or request.
- **SwRS-REVIEW-028**: When a writer runs the TODO action in a block editor on lines that are not wrapped, the page SHALL wrap each non-blank touched line in a TODO comment after its indentation, and unwrap them when every non-blank touched line is already wrapped.
- **SwRS-REVIEW-029**: When a document holds a thread comment as its own block, Markdown OKF Studio SHALL write a green chip with a speech bubble, labelled with the author of the first message and the number of messages, whose box lists each message with its author, date and text, and write any other thread comment as an ordinary comment chip.
- **SwRS-REVIEW-030**: When a preview shows an inline thread, the page SHALL add once to the body of the thread a reply text area, a Reply button and a Delete thread button, and send a reply or a deletion of the thread to the host with its source lines.
- **SwRS-REVIEW-031**: When the host receives a reply to an inline thread, Markdown OKF Studio SHALL, if the named lines are still exactly one thread comment and the document has not changed meanwhile, add one message above the closing marker under the author, change nothing else, and otherwise answer with the reason and leave the document unchanged.
- **SwRS-REVIEW-032**: When the host applies a delete of an inline thread, Markdown OKF Studio SHALL remove the lines of the thread and one surrounding blank line when both neighbours are blank or missing, remove the line break before a thread that ends the file, and change nothing else.
- **SwRS-REVIEW-033**: When the shown document is a Git-tracked file in a trusted workspace and the Diff choice is on, the host SHALL post to the page the line ranges of the shown text, unsaved edits included, that differ from the file at HEAD, and otherwise post an empty list only to take back the marks the page shows.
- **SwRS-REVIEW-034**: When the page receives line ranges, the page SHALL mark the innermost mapped element whose lines meet a range and draw a green bar for each marked block in one column at the left margin, as high as the block, without moving any block or text edge, and ignore a malformed range or range list.
- **SwRS-REVIEW-035**: When the page applies the Diff state, the page SHALL set the Diff button pressed with the hide label while the marks are shown and not pressed with the show label while they are hidden, hide or show the change bars at once, and show no marks and no button while the setting is false.
- **SwRS-REVIEW-036**: When the page receives line ranges that meet the lines of a front matter field, the page SHALL mark the properties table row of that field and draw one change bar for that row, and mark the whole table when a field present at HEAD is missing from the shown text and no row is marked.
- **SwRS-REVIEW-037**: When a reader opens the new comment box or the thread popover with its reply box, the page SHALL place it entirely inside the window, below its anchored text or above it when there is no room below, and move it with that text on every scroll, even when the text is out of view.
- **SwRS-REVIEW-038**: When a reader presses Escape or presses outside while the new comment box or a reply box is open, the page SHALL close it at once when its text is blank, and otherwise ask Discard or Keep editing inside the editor, dropping the text only on Discard.
- **SwRS-REVIEW-039**: When the document text changes while a thread of a comments file is orphaned and its quote is found again under the re-anchoring rules, Markdown OKF Studio SHALL post the thread on the found lines as no longer orphaned, without writing the comments file.
- **SwRS-REVIEW-040**: When the pointer is over a change bar itself, the page SHALL show a tooltip with the changed lines of the marked block that meet the changed ranges, and no tooltip over the block alone, while the bars are hidden, or in edit mode.
- **SwRS-REVIEW-041**: When lines were removed since the last commit with no line left in their place, the page SHALL show a red marker in the change column between the blocks around the removal, with a tooltip of the removed lines, and no marker while the Diff button is off or in edit mode.
- **SwRS-REVIEW-042**: When the reader clicks a change bar or a removed-lines marker outside edit mode, the page SHALL show the side-by-side diff card of that block or removal only, in place, and close it on a second click or on Escape, while the Side-by-side button keeps showing every card.
- **SwRS-REVIEW-043**: When a reader saves one comment or replies to a thread on a large document with edit mode off, the page SHALL recompute the style of at most 100 elements until the highlight of the new comment is drawn, or until the page has renumbered the lines below the thread.
- **SwRS-REVIEW-044**: When the page receives the comment threads again, the page SHALL change only the highlights, badges and orphan entries whose thread has another place or shown state than before, and measure its source positions again only when a block of the content can have moved.
- **SwRS-REVIEW-045**: When Markdown OKF Studio reads or writes a review thread of a Markdown source, Markdown OKF Studio SHALL take as the thread each thread comment the parser sees as HTML, with its resolved word, its comment elements and its start and end markers, and write texts that can end neither the comment nor the message.
- **SwRS-REVIEW-046**: When Markdown OKF Studio writes a new thread, Markdown OKF Studio SHALL place its two markers around the passage and its thread block below the top-level block so that the rendered page differs only by the hidden marker elements, and refuse when no placement keeps the page.
- **SwRS-REVIEW-047**: When a shown document holds thread blocks, Markdown OKF Studio SHALL post each thread as anchored, to be highlighted between its two markers, or as orphaned with one reason, to be listed in the Orphaned comments box, and keep it in the document in both cases.
- **SwRS-REVIEW-048**: When the host handles a create, reply, resolve, reopen, delete or retarget for a thread of the document, Markdown OKF Studio SHALL apply only the ranges of that action to the open document as one undo step, leave it unsaved and write no file, and refuse with its reason an action it cannot apply.
- **SwRS-REVIEW-049**: When the host handles the first reply, resolve or reopen of a thread read from a comments file, Markdown OKF Studio SHALL write the thread with that change into the open document and remove it from the file only once that edit is applied, and remove a deleted thread from the file only.
- **SwRS-REVIEW-050**: While review comments are turned off by their setting, Markdown OKF Studio SHALL offer no way to create or change a review comment, post no review thread, and refuse every create, reply, resolve, delete and retarget message with the reason that review comments are turned off, changing nothing.
- **SwRS-REVIEW-051**: While a large generated document is shown in the preview of a real VS Code window on the CI runner, the page SHALL show the Comment button after a selection and draw the highlight of a new comment, each within a maximum median time over three window launches.
- **SwRS-REVIEW-052**: When the writer saves a watched Markdown file and no watched file changes for the delay, Markdown OKF Studio SHALL print, through its watcher, the unified diff of the file against the content last reported, keep that content between waits, and report nothing for a touch, a reverted change or an untouched file.
- **SwRS-REVIEW-053**: When the agent replies to a thread, Markdown OKF Studio SHALL insert, through the comment command of the review skill, one comment element before the closing marker of that thread block in the format it reads, keep the thread open or resolved as it was, keep every other byte of the file, and refuse a reply it cannot write.
- **SwRS-REVIEW-054**: Where the review skill is shipped, Markdown OKF Studio SHALL keep it declaring the name review and an argument hint that offers the inline form and files, within 160 lines, linking to no file outside its folder, and with two scripts that declare inline script metadata with no dependency and import only the standard library.
- **SwRS-REVIEW-055**: When a Markdown document is saved while review comments are on, Markdown OKF Studio SHALL move each thread start marker that ends a text line just before an ATX heading, whose end marker is inside that heading, to the first character of the heading text, changing nothing else.
- **SwRS-REVIEW-056**: While the side-by-side diff is on, in read mode, for a document of which the host posts a baseline marked unavailable, the page SHALL show one status message at the top of the content that says that no comparison with the last commit is available, and no card.
- **SwRS-REVIEW-057**: When Markdown OKF Studio reads or writes a review thread whose thread block holds a target element, Markdown OKF Studio SHALL take as its code target the block rank, the start and end positions and the unescaped text of that element, and read as not valid a thread block whose target element it cannot read for certain.
- **SwRS-REVIEW-058**: When Markdown OKF Studio reads an anchored thread with a code target, Markdown OKF Studio SHALL take as its passage the stored text at the stored start in the code block the target names, else its nearest occurrence in that block, else none, and leave the stored target unchanged.
- **SwRS-REVIEW-059**: When the preview shows a thread whose code target is found, the page SHALL highlight exactly the characters of that passage in the code block without changing the text of the block, and open the thread when the reader clicks the highlight.
- **SwRS-REVIEW-060**: When the preview shows an anchored thread whose code target is not found, the page SHALL badge the code block the target names, else the whole commented block, and show above the messages of its popover that the commented passage is no longer in this code block.
- **SwRS-REVIEW-061**: While the popover of a writable thread with a found code target is open and its markers wrap the code block itself, the page SHALL show a grip at each end of the highlight that moves that end by code point within the block and sends the new target on release.
- **SwRS-REVIEW-062**: When the reader selects a passage of one code block while a thread popover is open or was last open, the page SHALL offer a Set target button beside the Comment button where the thread can take that passage, and send the thread id and the target when it is pressed.
- **SwRS-REVIEW-063**: When the host receives a retarget message, Markdown OKF Studio SHALL drop it unless it holds a thread id and a valid code target or image target, and handle a valid one whatever render revision it names.
- **SwRS-REVIEW-064**: When the host handles a valid retarget of a thread whose block between its markers holds the passage at the sent positions, Markdown OKF Studio SHALL write the target element of that thread block alone, as one edit list and one undo step, and otherwise refuse and write nothing.
- **SwRS-REVIEW-065**: When a thread block holds a target element of kind image, Markdown OKF Studio SHALL read the picture rank, its address as written and its frames, and take the block as not valid when that element cannot be read for certain.
- **SwRS-REVIEW-066**: When a reviewer comments on a picture, the page SHALL count and take frames on Markdown, reference, HTML, image directive and figure pictures, SVG files and inline SVG pictures, and take none on a diagram file, an undrawn SVG, a broken picture, a picture without a native size, included content, an open block editor or a footnote-leading picture.
- **SwRS-REVIEW-067**: When the reviewer draws a frame, the page SHALL store it in the native coordinates of the picture, converted from the box where the picture is drawn, whatever the preview zoom, the page width, the margins and the shown size.
- **SwRS-REVIEW-068**: When the document is read, Markdown OKF Studio SHALL take the target of a picture thread as found when the picture of its rank between its markers exists and has the address it names, and otherwise as not found, looking nowhere else and rewriting nothing.
- **SwRS-REVIEW-069**: When the reviewer drags on a picture that takes frames while comments are shown, the page SHALL draw a frame, open the Comment box and, on save, have the host write the markers around the picture and the target in one undo step, or refuse and change nothing.
- **SwRS-REVIEW-070**: When the target of a picture thread is found, the page SHALL draw its frames over the same parts of the picture in place of the outline of the whole picture, whatever the zoom and shown size, changing neither the layout, the copy nor the export, and open the popover of the thread from a frame.
- **SwRS-REVIEW-071**: When the target of a picture thread is not found, the page SHALL keep the thread on its markers with the outline of the whole picture or the badge of the block and tell in its popover that the framed image is no longer here, without listing the thread as orphaned.
- **SwRS-REVIEW-072**: While the popover of a thread with a found image target is open on a preview that offers Reply and shows comments, the page SHALL let the pointer move each drawn frame and resize it with eight grips inside its picture, and send the whole new target to the host when the drag ends.
- **SwRS-REVIEW-073**: While the popover of a thread with a found image target of two frames or more is open on a preview that offers Reply and shows comments, the page SHALL offer on each drawn frame a control that removes it and sends the remaining target to the host at once.
- **SwRS-REVIEW-074**: While a thread popover is open on a preview that offers Reply and shows comments, the page SHALL let a drag on a picture that the open thread can take frames on draw a frame and send the new target of that thread to the host.
- **SwRS-REVIEW-075**: When the page sends a new image target for a thread, Markdown OKF Studio SHALL either write it into the target element of that thread alone as one undo step, keeping every untouched frame as stored, or refuse it and write nothing.
- **SwRS-REVIEW-076**: When a reviewer creates, replies to, resolves, reopens, moves into the document, retargets or deletes a review thread and the change to the document is thread-only, the host SHALL update the shown page in place with the page of the new text, and otherwise, or when the page does not confirm within 2 seconds, render the current text as before.
- **SwRS-REVIEW-077**: When the page shows a card for a changed block, Markdown OKF Studio SHALL mark the removed words on the left and the added words on the right, comparing the block at the last commit with the current block word by word, and mark every word of both when the comparison would be too large.
- **SwRS-REVIEW-078**: When Markdown OKF Studio compares the text at the last commit with the current text, Markdown OKF Studio SHALL report the differing lines as hunks of line ranges, merge hunks that only blank lines separate, ignore differences of line endings, and report one hunk when the difference is too large.
- **SwRS-REVIEW-079**: When the host changes a review comments file, Markdown OKF Studio SHALL run the changes of that file one after another on its latest content, write each through a temporary file renamed onto it, and never write into a comments file that is a symbolic link.
- **SwRS-REVIEW-080**: When the agent lists the threads of a Markdown file, Markdown OKF Studio SHALL show through the comment command of the review skill each thread with its state and, for a thread that holds one, its code target or its picture target.
- **SwRS-REVIEW-081**: When the agent follows the review skill, Markdown OKF Studio SHALL tell it to choose the stream wait when a tool wakes it on each output line and the one-shot wait as a blocking shell call otherwise, to start an ended stream again without the fresh option, and to stop the stream on leaving.

</details>

## Autonomous decisions

- The subject of the review-skill requirements is "Markdown OKF Studio" (the choice that matches the rule of one product subject), a form-only change in StRS-REVIEW-008.
- Requirements that may belong to another scope stay where they are: SwRS-REVIEW-051 (preview performance, seems `preview`), 052 to 054 (watcher, comment command, review skill, could be `delivery`).

## Known gaps

- Texts were checked against the scenarios and spot-checked against the code, not code-verified one by one.
- **UNVERIFIED:** `just preflight` has not run on this head (static stage only on Windows); CI is the judge of the heavy stages.

<details>
<summary>Details</summary>

## Test plan

- [x] New or changed tests: the wording test is adjusted; no behaviour change
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: No user-facing change
- [x] Local gates at `6dea2b4` (carried to `9704551`, clean rebase onto the editing PR): `just check` passes (unit: 7253 pass, 0 fail, 15 todo); `just requirements-ids-check` passes; `just check-markers` passes; wording script: 0 warnings in the scope
- [x] Review: approved at `9704551` (carried from `6dea2b4`, second pass)
- [x] Verified at `9704551` (carried from `6dea2b4`)
- [x] CI green at `6dea2b4`, not yet read at `9704551` (pull request checks, and the heavy run of the branch after one rerun of a flaky real-window job)

</details>

## Internal references

CR-630, part 3b of the requirement-texts rewrite; its base is the editing part (CR-622).
