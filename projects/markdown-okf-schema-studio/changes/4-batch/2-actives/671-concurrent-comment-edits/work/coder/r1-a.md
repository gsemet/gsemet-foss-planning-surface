# CR-671 round 1, package A (contract)

Result: done. A1 done, A2 done, A3 done, A4 done (below).
Gate: `fnm exec -- just check`: failed on `check-exports` (A's unused alert constants, now fixed) and `unit` (that same test, `svgBreakout` timeout, 4 `cfmSpec.browser` tests: `out/embed/host/` not built). After the fix and `npm run bundle`, `bundle:web-host`, `compile`: `check:exports`, `check:limits`, `check:markers` and the 4 failed test files (27/27) pass. The whole `just check` was not run again; every other step passed.
Note: the failing `cfmSpec.browser` file left a browser open and hung the unit step; I stopped that one test process of my run by its id.
open: none
New SwRS: `SwRS-MDOKFSTUDIO-REVIEW-084` (a new comment follows its passage), `SwRS-MDOKFSTUDIO-REVIEW-085` (a typed comment or reply is kept, reload included). Scope review, `proposed`; scenarios are still scaffold text, for F.

## Where it is

- `src/core/protocol/commentMessages.ts` (new): `PostedCommentThread`, `previewComments` and `previewThreadChange` (moved), `previewCommentResult`, `previewCommentBoxLocateResult`, `CommentBoxPlace`, `CommentOutcomeFields`, `isCommentBoxId`, `isCommentSelection` (moved), their validators, and the three alert constants. `hostToPage.ts` re-exports its types only: import the constants and functions from `commentMessages`.
- `pageToHostMessages.ts`, `pageToHost.ts`: the three new page messages and the optional `boxId`.
- `session/modeGate.ts` (all three are `read`), `session/pageMessages.ts` (gates, mode refusal echoes `boxId`), `host-web/webPanel.ts` (the locate's picture address goes back to its placeholder).
- `src/session/features/commentBoxes.ts` (new, for C): `registerCommentBoxes`, called from `comments.ts` (779 of 800 lines). Three stubs: nothing is kept, a locate is not answered.

## The contract

A box is a new-comment box or a reply editor. The page gives it a `boxId`: 1 to 100 characters, unique for the life of the preview across page and window reloads (time plus random, not a counter). Every message has the usual envelope (`documentId`, `revision`, `requestId`).

### Page to host

| Message | Fields | Sent when | Gate |
| --- | --- | --- | --- |
| `previewCommentBoxOpen` | `boxId`; envelope `revision` = the render the selection was read from | a new-comment box opens, any way. Not for a reply editor | `document` |
| `previewCommentCreate` | as today, plus optional `boxId` | Save | `comment` |
| `previewCommentReply` | `threadId`, `body`, optional `boxId` | Reply | `comment` |
| `previewCommentBoxClose` | `boxId` | saved, discarded, cancelled, closed empty, or folded by "Select again". Never on hide or reload | `own-id` |
| `previewCommentBoxLocate` | `boxId`, optional `selection` and `target` | a freshly loaded page, once per kept box of the shown document that is not folded | `document` |

- Open: no answer. A second open with the same id replaces the entry. Override the envelope `revision` with the origin revision, as the create already does.
- Create: keep sending the `selection`, `target` and `revision` of the box as it was opened, even after a reload or a locate: the host follows them from the text it holds. Frames on a picture: `line`, `endLine` and `image` as opened (rank in the old text), the frames as they are now, and `src` as the picture's address in the page now (`planImageThread` matches it against the current render).
- Locate: `selection` and `target` are those of the box as opened; a reply editor sends neither (a `target` without `selection` is rejected). Send no open before or after it: an open would replace the held text with the new render.

### Host to page

`previewCommentResult` (now addressed to the document, not the render, so it counts for a page at another revision): `ok`, `kind`, `reason?`, `threadId?`, `unchanged?`, and new:

- `boxId?`: echoed from the create or reply.
- `conflict?: true`: refused create or reply only. The box keeps the text, shows `reason` as its whole alert, offers "Select again" and Cancel, not Save.

`previewCommentBoxLocateResult` (addressed to the document; compare its `revision` with the page's own): `boxId`, `place?`, `conflict?`, `reason?` (2000 characters at most), `outcome?: { ok, reason?, conflict?, threadId? }`, `pending?: true`.

- New-comment box: `place`, or `conflict` with `reason`, unless `outcome.ok` says it was saved.
- Reply editor: `outcome` or `pending`, or only `boxId`.
- `place = { line, endLine, selection?, target? }`: where the passage is now, only to anchor and draw the box. `selection` only when the elements read the same. `target` is the `CodeTarget` with its new positions, or the `ImageTargetRequest` with new `line`, `endLine`, `image` and `frames`/`src` as sent (take the picture's address from the page, not from there).
- `pending`: a Save or Reply is still running and its `previewCommentResult` follows.
- The page applies `outcome` only to a draft that was waiting for an answer, and may get both a result and an outcome: apply once. A waiting draft that gets neither keeps its text with Save enabled.
- A locate that finds a saved box: discard the draft and send the close.

### What the host keeps (C)

Per `boxId` (with its `documentId`), from the first message that names it until its close:

1. The text of the render named by the open. The open can arrive after the stage moved on, so keep the texts of the last few renders, those reached by `previewThreadChange` included. One text per box at most; share the string.
2. How its last Save or Reply ended: cleared and marked running when a new one starts, set when it ends. It is what `outcome` and `pending` answer.

Release on close and on preview dispose, not on a reload, a hidden box or a document switch. A cap is fine (suggest 32 entries, oldest dropped); a dropped box falls back to today's rule.

- Create with `boxId`: the held text is the old text for `followPassage.ts` (see `r1-b.md`), whatever the message `revision` says. No held text (unknown id, window reload): treat it as an older render even if the revision number matches (versions restart), so today's rule (`exact` and `onlyPassage`) accepts or it is a conflict.
- Locate of an unknown box: with `selection`, today's rule, else `conflict` with the "unsure" alert; a reply editor gets `{ boxId }` only.
- `conflict` and `reason`: passage changed or gone, `COMMENT_PASSAGE_CHANGED_ALERT`; doubtful, no old text and today's rule refuses, a planner answering `DOCUMENT_CHANGED`, or changes that never stop, `COMMENT_PASSAGE_UNSURE_ALERT`; `CANNOT_PLACE_COMMENT` keeps its own reason; a reply to a removed thread, `COMMENT_THREAD_REMOVED_ALERT`. Any other refusal has no `conflict`.
- `postResult` in `comments.ts` does not send `boxId` or `conflict` yet: add them. Only the dispatcher's mode refusal echoes `boxId` today.

### Page (D)

- `commentCompose.result` matches on kind and `awaiting`; match on `boxId` as well. Route `previewCommentBoxLocateResult` in `hostHandlers`.
- Drafts live in page state: `scrollCore`'s `stateSnapshot` builds a new snapshot that replaces the state, so carry the drafts key over.
- The `comment` gate still needs the `requestId` of the current render: a create or reply sent from a page one render behind is dropped without an answer (today's 15 s "No answer" keeps the text). Unchanged here.

### Canvas (E)

No canvas-only message. The canvas runs the same session handlers, and `webPanel.ts` already maps the picture address of the locate. If the canvas host restarts, nothing is held: today's rule, as above.

## For F

- When `REVIEW-084` and `085` get `scenarios:`, their `@tests_req` markers need `#S<n>`: `hostToPage.test.ts`, `pageToHost.test.ts`, `webPanel.test.ts`, `modeGate.test.ts`, `followPassage.test.ts`.
- `TRUST-016` S7 says the result "is addressed to the shown render": now the document. `TRUST-012` (addressing table) and `TRUST-013` (gate table) lack the new types.
- I regenerated the review index and coverage lists (`REVIEW-002` `derived_by` and links, `REVIEW-015` and `076` files): generated fields only. No `log.md` entry yet.
