## Summary

The published requirements site showed no test under "Tested by" for 14 of the 15 paths of the review use cases, and none under "Accepted by" for 11 of them. This adds walks that go through every step of those paths, so the site tells the truth about what is proven. It also gives a test to every review scenario that no test marked.

The walks and the scenario tests found two bugs, fixed here: a thread of a comments file could keep the wrong line after typing or removing lines just before it, and a thread around a whole block also highlighted buttons of edit mode.

## Deliverables

| Column | Where the walks run |
| --- | --- |
| "Tested by", 10 paths | the built page in Chromium over the real host logic, files in memory (`visual-3`) |
| "Tested by", rename and comparison with Git, 4 paths | the real host code over an in-memory VS Code window and a real Git repository (`visual-3`) |
| "Tested by", the review with an agent | the shipped review skill's own commands (unit tests) |
| "Accepted by" | real VS Code, in a new `review-annotations` acceptance shard and in completed integration tests |

```mermaid
flowchart LR
  T[walk] -->|acts as a user| P[built page in Chromium]
  P --> H[real host and session code]
  H --> F[files in memory, or a window in memory with Git]
  R[review walk] -->|runs commands of SKILL.md| W[watcher and comment CLI]
```

## Changes

- `test/walks/review.test.ts`: the new walks. The walk bench gains undo and save, the window in memory gains a file rename and the built-in Git extension.
- `test/integration/acceptance/review-annotations.acceptance.ts`; existing integration tests completed.
- The review-with-an-agent walks take their commands from `skills/review/SKILL.md` and fail when the skill no longer gives one.
- Fix: lines typed at the start of a comments-file thread's line, or a whole line removed just above, move the stored line (`anchoring.ts`), with a test.
- Fix: edit-mode insert buttons are never highlighted by a thread around a block (`commentPlan.ts`), with a test.
- Three requirements that contradicted the product now describe it, with no behaviour change:
  - a resolved orphaned comment says ", resolved" and has no style of its own;
  - a comment of over 10 000 characters is dropped with no message, an empty one and one with an invalid position are dropped too, and a blank one is answered;
  - in edit mode the change marks, the removed-lines marker included, stay visible but cannot be clicked.
- Scenario tests added or marked, and markers that named the wrong scenario corrected.
- CI: `review-annotations` joins the acceptance matrix.
- Documentation: requirements guidelines and `docs/how-we-test.md`.

## Impacts

The two fixes above are the only changes a user notices. No screenshot: both are behaviours that the tests show.

## Blast radius

Grade: 2. Two small fixes in comment placement and highlighting, more tests and a CI acceptance shard; a plain revert restores the previous behaviour and pipeline.

## Human decisions

- In the review-with-an-agent path only, the test plays the agent by running the commands of the shipped review skill.
- A walk may run over a simulated VS Code window; only VS Code is simulated.
- A product bug found by a walk or an acceptance is fixed in this pull request with a small change and a test, although it was planned to change tests only.
- Where a requirement contradicts reasonable behaviour of the product, the behaviour is kept and the requirement is corrected.

## Autonomous decisions

- The marker of removed lines staying visible in edit mode is taken as intended, like the change bars beside it, so the requirement was reworded and no style was changed.

## Known gaps

- The walk of the review with an agent cannot show that a real agent asks in the chat before doing anything other than editing or replying.
- The `review-annotations` acceptance shard runs on pushes to `main` or on demand, not on pull requests.

## Test plan

- [x] New or changed tests (each walk fails when its path is broken, list below)
- [x] Requirements: scenario 019 S9 added; 009 S8, 013 S9, 041 S3 and 046 S1 reworded, markers added and corrected, `just requirements-update`
- [x] Changelog: one line under `## Unreleased` for each fix
- [x] Local gates: `just check` passed at 182c7be; for the later commits, `just requirements-lint` and the touched unit tests passed at 3c92ed2
- [x] Review at 3c92ed2
- [x] CI green at 3c92ed2
- [x] [Heavy run](https://github.com/gsemet/markdown-okf-schema-studio/actions/runs/52194850498) of the real VS Code jobs green at 182c7be (later commits change tests, requirement texts and CI time limits)

## Internal references

<details>
<summary>CI times and the limits set from them</summary>

| Job | On `main` at 1b84627 | Heavy run at 182c7be |
|---|---|---|
| visual-3 | 303 s | 325 s (284 s in the pull request run) |
| static-unit | 358 s | 332 s |
| static-windows-unit | 475 s | 376 s |

Acceptance shards at 182c7be, job: rendering-core 116 s, trust-security 100 s, lifecycle-sync 99 s, review-annotations 75 s (test step 71, 70, 62 and 40 s). The limits stay 5 minutes for the job and 3 for its test step. `visual-3` is under its 540 s spread threshold. Seconds per bench walk in the pull request run at a450680:

| 001 S1 | 001 S2 | 002 S1 | 002 S2 | 003 S1 | 003 S2 | 004 S1 | 004 S2 | 005 S1 | 005 S2 | 005 S3 | 006 S1 | 007 S1 | 007 S2 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1.4 | 0.8 | 0.8 | 0.8 | 1.1 | 1.7 | 0.7 | 1.0 | 0.6 | 0.8 | 0.9 | 1.7 | 1.9 | 2.1 |

In that run `visual-3` took 335 s, `static-unit` 279 s and `static-windows-unit` 356 s.

</details>

<details>
<summary>Each walk fails when its path is broken (temporary breaks, not committed)</summary>

| Walk | Break in src/ | Failed assertion |
|---|---|---|
| 001 S1 | `commentPopoverView.ts`: toLocaleString to toDateString | "each comment with its author, date and text" |
| 001 S2 | `core/comments/inFileThreads.ts`: reason always "the start marker is missing" | "the reason" |
| 002 S1 | `page/modules/commentCompose.ts`: rect.bottom + 6 to + 200 | "the Comment button is near the selection" |
| 002 S2 | `core/comments/inFileFormat.ts`: " resolved" not written | time out waiting for the block to say resolved |
| 003 S1 | `session/features/comments.ts`: fix 1 neutralized | "each highlight on its passage" |
| 003 S2 | `host-vscode/activation.ts`: rename handling, `local: false` | time out waiting for the comments file under the new name |
| 004 S1 | `core/render/commentMarkers.ts`: chip label "note" | "one chip labelled comment" |
| 004 S2 | `page/modules/inlineEditActions.ts`: TODO_OPEN changed | "each line in a TODO comment" |
| 005 S1 | `core/comments/inlineThread.ts`: reply lines without indent | "the reply in the document" |
| 005 S2 | `core/comments/inlineThread.ts`: blank() always false | "the lines of the thread and one blank line are gone" |
| 005 S3 | `page/modules/commentPlan.ts`: fix 2 removed | "the paragraph highlighted" |
| 006 S1 | `host-vscode/headBaseline.ts`: HEAD text empty | "a bar on the edited and on the added paragraph, on no other block" |
| 007 S1 | `page/modules/sideBySide.ts`: base and current swapped | "the last commit is left, the current text right" |
| 007 S2 | `session/features/incomingChanges.ts`: setSideBySide always on | "and shows no card" |
| 007 S1 (removed words) | `page/modules/sideBySide.ts`: removed words not marked | "the removed words are marked" |

</details>

<details>
<summary>The walks act only as a user</summary>

A search of `test/walks/review.test.ts` for `postMessage|acquireVsCodeApi|.send(|controller|hooks|manager.|window.__|previewComment|previewThread|dispatchEvent` finds nothing.

</details>

<details>
<summary>Rename and Git in the window in memory</summary>

The built-in Git extension of the walk window answers with the output of `git show` in the walk's own repository. VS Code is shown doing the same by `renameTakesTheCommentsAlong` (`commentAnchors.test.ts`) and `scenarioIncomingChanges` (`realWindowGaps.ts`).

</details>

<details>
<summary>What was added to each completed test</summary>

- `commentAnchors.test.ts`, split into one function per behaviour: an in-file thread beside the three comments-file threads; page highlights checked after typing and save; typing with real keys and two cursors; save with Ctrl+S; rename with F2 in the Explorer (was a WorkspaceEdit), same threads, then the highlight under the new name. Wrong markers removed: 008#S3, 008#S4, 019#S4, 019#S6, 023#S4.
- `commentTitleWindow.ts`: `opensTheCommentChip` (chip labelled "comment", text hidden, shown by a click, hidden again), and the marker 003#S2.
- `realWindowGaps.ts`: `seesTheChangesSinceTheLastCommit` (Diff hides the bars without moving a paragraph, and back); side-by-side navigation also turns the mode off in the second document and checks the first after Back; the Comment box lies next to the word and inside the window; create and reply/resolve split into two marked functions.
- `tableCommentUndo.ts`: marker only (001 S2). `inlineThread.test.ts`: markers only (031#S3, 032#S1). `blockKeys.ts` already accepted 004 S2.
- `scripts/marker-baseline.json`: the `commentAnchors` entry is gone; no entry added.

</details>

<details>
<summary>Review scenarios that had no test, and the test that marks each</summary>

| SwRS scenario | Test that marks it |
|---|---|
| 001#S3 | core/comments/commentModel.test.ts: T42: hostile strings stay plain data and unknown fields are dropped |
| 001#S5 | core/comments/commentModel.test.ts: T42: serialization is stable: fixed key order, 2 spaces, trailing newline |
| 002#S1 | core/preview/commentContrast.test.ts: comment thread text reaches WCAG AA 4.5:1 on its surface in every theme mode |
| 003#S2 | core/preview/previewStylesGutter.test.ts: edit mode titles an open comment with its literal tag in code font (+1 more) |
| 004#S5 | session/documentComments.requirements.test.ts: the same invalid comments file warns once, changed invalid content warns again |
| 008#S2 | session/reviewReqComments.requirements.test.ts: an orphaned thread whose quote returns is posted again on its lines, nothing is  |
| 008#S11 | page/modules/commentThreads.test.ts: the page takes only the well-formed threads of the message, each under its own k |
| 009#S8 | page/modules/commentThreads.test.ts: a resolved thread is drawn resolved on its highlight, badge and orphan entry; an |
| 009#S11 | page/modules/commentThreadsLongDocument.test.ts: CR266: a quote with a word the wrapped text does not hold stays a badge |
| 010#S5 | page/modules/reviewReq.requirements.test.ts: the popover is at most 360 px wide and stays 8 px inside the pane edges |
| 010#S6 | page/modules/commentThreads.test.ts: T42 r2: Escape stops propagation only when it closed a popover (+1 more) |
| 011#S3 | page/modules/commentThreads.test.ts: T44 r2: a long quote that occurs once elsewhere is placed, not orphaned |
| 011#S6 | page/modules/commentThreads.test.ts: T45: orphaned true goes to the box even when the quote is on the page (+2 more) |
| 012#S3 | page/modules/commentCompose.test.ts: T43: the button is hidden while busy (block editor, block selection) and while t |
| 012#S5 | page/modules/commentCompose.test.ts: T43: Cmd/Ctrl+C and Shift+click are not intercepted |
| 012#S6 | page/modules/commentCompose.test.ts: T43: the keyboard shortcut opens the box for the current selection |
| 013#S1 | page/modules/commentCompose.test.ts: the box is a dialog with the quote and an empty text area; Cancel closes it and  |
| 013#S2 | page/modules/commentCompose.test.ts: T43: Escape cancels the box, Cmd/Ctrl+Enter saves, an empty body posts nothing (+1 more) |
| 013#S4 | page/modules/commentCompose.test.ts: the box is a dialog with the quote and an empty text area; Cancel closes it and  |
| 013#S5 | page/modules/commentCompose.test.ts: T43: typing in the box is not seen by other key handlers, and the box text is da |
| 013#S6 | page/modules/commentCompose.test.ts: T43 r2: results of other kinds, or without a pending save, are ignored (+1 more) |
| 013#S8 | page/modules/commentCompose.test.ts: T43 r2: no answer in time keeps the text, says so, and a late ok still closes th |
| 013#S9 | session/documentComments.requirements.test.ts: a blank or too long comment or reply is answered as empty and nothing is written (+1 more) |
| 013#S13 | page/modules/commentThreads.test.ts: T43: Cmd/Ctrl+Enter sends a reply and keys typed in the reply box stay there |
| 013#S14 | page/modules/commentThreads.test.ts: T43: a reply over 10000 characters is cut by the box and refused by the page |
| 013#S15 | page/modules/commentThreads.test.ts: T43 r2: no answer keeps the text, says so, and a late ok still empties the box |
| 016#S1 | core/comments/commentEditing.test.ts: T43: resolveAuthor uses the setting, then Git, then the OS user, then Anonymous |
| 016#S2 | core/comments/commentEditing.test.ts: T43: resolveAuthor uses the setting, then Git, then the OS user, then Anonymous |
| 016#S3 | core/comments/commentEditing.test.ts: T43: resolveAuthor uses the setting, then Git, then the OS user, then Anonymous |
| 017#S8 | core/protocol/pageToHost.test.ts: T43: previewCommentCreate and previewCommentReply validate selection, id and bod |
| 019#S7 | integration/commentAnchors.test.ts: keepsThreadsOnTheirText |
| 020#S2 | core/comments/anchoring.test.ts: T45: reanchorThreads updates moved threads, keeps orphans untouched and loses no |
| 021#S6 | core/comments/anchoring.test.ts: T45: two fuzzy matches far apart are ambiguous and orphan the thread |
| 021#S7 | core/comments/anchoring.test.ts: T45: the cost stays bounded for a large document and many fuzzy threads |
| 021#S8 | core/comments/anchoring.test.ts: a thread after the fuzzy budget is used up is not searched for again |
| 023#S1 | integration/commentAnchors.test.ts: renameTakesTheCommentsAlong (+1 more) |
| 023#S2 | session/reviewReqComments.requirements.test.ts: a document moved to another folder takes its comments file there |
| 023#S5 | session/reviewReqComments.requirements.test.ts: a renamed document takes its comments file along and names itself in it |
| 023#S6 | session/reviewReqComments.requirements.test.ts: a folder, a comments file itself and a file that is not local move no comments f |
| 024#S5 | core/render/commentMarkers.test.ts: a raw HTML table next to comments is unchanged (+3 more) |
| 025#S2 | core/render/commentMarkers.test.ts: the word TODO in prose becomes a green chip and the rest of the sentence is unch |
| 025#S3 | core/render/commentMarkers.test.ts: TODO in code, inline code, link text and URLs is left alone |
| 025#S5 | core/render/commentMarkers.test.ts: a TODO comment is detected in any case, with or without a colon, on one or sever |
| 026#S2 | page/modules/chipToggle.test.ts: Enter and Space on the chip toggle it, other keys and other targets do not |
| 026#S3 | page/modules/chipToggle.test.ts: Enter and Space on the chip toggle it, other keys and other targets do not (+1 more) |
| 026#S7 | page/commentThreadActionInChromium.test.ts: opening and closing a comment box above the text being read does not move that t |
| 026#S8 | core/preview/previewStylesGutter.test.ts: the comment boxes (compose, thread popover, open comment) have square corners |
| 027#S4 | session/reviewReqIncoming.requirements.test.ts: the value of preview.showComments is posted to the page when the settings change |
| 027#S10 | page/runtimePageControls.test.ts: T15: previewShowComments sets the show-comments attribute of the page, stale ids |
| 028#S1 | page/modules/editActions.test.ts: the table of `editActions todo` cases |
| 028#S2 | page/modules/editActions.test.ts: the table of `editActions todo` cases |
| 028#S3 | page/modules/editActions.test.ts: the table of `editActions todo` cases |
| 028#S4 | page/modules/editActions.test.ts: the table of `editActions todo` cases |
| 028#S5 | page/modules/editActions.test.ts: the table of `editActions todo` cases |
| 028#S8 | page/modules/slashMenu.test.ts: P11: the registry's aliases find the expected command first |
| 030#S1 | page/modules/inlineThread.test.ts: an open thread gets a reply box and a Delete button once, and apply is idempoten |
| 030#S6 | page/modules/inlineThread.test.ts: an empty reply is not sent, and a refusal keeps the text and says why |
| 031#S2 | core/comments/inlineThread.test.ts: a reply keeps the indentation and the text after the closing marker (+1 more) |
| 031#S3 | core/comments/inlineThread.test.ts: an author is written on one line (+1 more) |
| 032#S2 | core/comments/inlineThread.test.ts: deleting takes one surrounding blank line when both neighbours are blank (+1 more) |
| 032#S5 | core/protocol/pageToHost.test.ts: previewThreadReply and previewThreadDelete validate the lines, the edit id and t |
| 033#S2 | session/reviewReqIncoming.requirements.test.ts: a render schedules the marks after 300 ms and a second render replaces the pendi (+3 more) |
| 033#S8 | host-vscode/headBaseline.test.ts: T16: the base is cached by path and commit, a new commit fetches again |
| 034#S3 | page/modules/incomingChanges.test.ts: T16: one bar per marked block in a layer, at the block's top and height, nested  |
| 034#S8 | page/modules/incomingChanges.test.ts: ranges that are not a list clear every mark |
| 035#S1 | page/runtimePageControls.test.ts: T17: the Diff button flips the marks, posts the preference and keeps the state (+1 more) |
| 035#S5 | page/runtimePageControls.test.ts: T17: the Diff button is hidden through the document attribute when the setting i (+1 more) |
| 039#S2 | session/reviewReqComments.requirements.test.ts: an orphaned thread whose quote returns is posted again on its lines, nothing is  |
| 043#S2 | page/commentRestyle.test.ts: replying to a thread of a large document restyles at most 100 elements and renum |

</details>

<details>
<summary>Markers that named the wrong scenario</summary>

Numbers are scenarios of the named requirement; "x to y" means the marker moved.

- 001-005: blockTagTitle 003#S1,S4 to PREVIEW-070#S1. commentMarkers "literal edit-mode tag" 003#S3 to S4, S3 added to "TODO detected". holes "valid sidecar returns" 004#S6,S7 removed. commentEditing "invalid file never overwritten" 004#S3,S4 to S6. baselineDiff "raw scripts" 005#S1 to S2. reviewReqIncoming: 005#S1 to S2, 005#S4 removed, 005#S6 to S5. commentModel "valid file parses" 001#S2 added; commentContrast 002#S2 to S1.
- 007-009: sideBySideCards 007#S1 removed, another 007#S1 to S2. runtimePageControls 007#S4 removed. reviewReqComments 008#S8 removed. commentThreads 009#S9 to S6, 009#S4 removed, 009#S1,S6 to S3. LongDocument 009#S2,S9 to S11.
- 011-013: commentThreads 011#S4 removed from one test, 011#S4 to S6, 011#S1,S4 to S6, 011#S4 added to two tests. commentCompose 012#S2 removed. diagReq.diagrams 012#S4 removed. commentCompose 013#S7,S16 removed (now S8), 013#S11 to S6. commentThreads 013#S7 to S15.
- 015-017: resolveAuthor 016#S5,S6 to S1,S2,S3,S5. package-contract 016#S5 to S6. commentEditing symlink and temp/rename tests 015#S2 removed (they keep S5 and 079#S3). fileRename 015#S2 to 079#S3. documentComments "a move that cannot be made" 015#S8 added. pageToHost 017#S8 added; resolve/delete validation 017#S6 to S11.
- 019-023: anchoring 019#S5 removed from shift endLine; 020#S6/S8 on "cost stays bounded" to 021#S7; 021#S4 to 020#S13 ("resembles old lines"); 020#S13 removed from "lines inserted above"; 020#S5 removed from "short quote surroundings disagree"; 020#S12 added to "several copies"; 020#S4,S13 to S3; 021#S3 removed from the small-edit test; two new tests for 021#S3 and S8. reviewReqComments rename 023#S3,S4 to S1,S5; 023#S6 added.
- 024-027: commentMarkers 024#S7 removed from the inline comment; 024 list markers moved (S4 to S5 before and after lists, S8 to S5 on one line, S3,S6 to S5 in list items). chipToggle 027#S3 to S1,S2. previewStylesGutter and commentStyles 026#S6 removed; gutter 027#S3 to S7. reviewReqIncoming 027#S1,S2 to S4. commentsToggle 027#S3 removed, S5 added. runtimeCommentsHidden 027#S9 removed. commentThreads 027#S9 to S8 (twice).
- 028-032: editActions 028#S7 to S1..S5, "toggle own inverse" to S3, S7 registry test added. THREAD markers of commentMarkers, inlineThread, holes, cardsTabs and gutter repaired (029#S1 to S5); cardsTabs 029#S5 removed. page inlineThread 030 markers S4 to S1, S2 to S3, S3,S5 to S5,S6. pageToHost 031#S5 to S8, 032#S3,S4 to S4,S5. sourceEdits 032#S3 to S1.
- 033-043: lineDiff 033/034 scenarios remapped to S5, S6, S7. headBaseline 033#S11 to S8, S4 to S11. reviewReqIncoming 033#S6 removed (still marked elsewhere), S2,S3,S4 added. incomingChanges 034 and runtimePageControls remapped (S2 to S6 there, 035#S2 to S1). incomingChanges 036#S2,S3 to S1,S2; "range on line 1" S3 to S2. changeBarTooltipStyles 041#S3 to the tooltip test; 041#S2 and 042#S2 removed (keeps S1). incomingChanges removal test 041#S1 also S2,S3. reviewReqComments 039#S4 to S2. commentRestyle 043#S1 to S2.
- 045-079: commentInContainer 045#S1 to S8. imageTarget 045#S3 to 066#S1. imageComments 064#S3 to S6. retargetComments 064#S5 removed. imageRetarget 067#S2 to S1. wordDiff 077#S2 to S1 or removed, 077#S1 removed, shared-word ratio to 007#S1. lineHunks 077#S1 to 078#S1, 078#S2 to S1, 078#S1 to S2. sideBySideCards 077#S2, hostToPage.holes 078#S1, nodeServices 079#S1, documentComments 079#S1, reviewReq 079#S2 removed. commentEditing queue tests 079#S1 added, "invalid file never overwritten" 079#S2 added.

</details>

🤖 Generated with [Claude Code](https://claude.com/claude-code)
