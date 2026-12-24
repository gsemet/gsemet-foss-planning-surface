# CR-671 round 1, package D (page)

Result: done. D1 to D6 done (below).
Gate (`fnm exec --`): `tsc --noEmit`, `check:browser`, `check:limits`, `check:boundaries`, `check:markers`, `check:exports` pass. `node scripts/node-test.mjs pkg-d` on a private outDir (since removed): `test/page/modules` with `test/core/preview` 1591/1591, `test/page/*.test.js` 1965/1965. Whole `just check` not run (brief).
open: one, "Looks not compared with the mocks".

## Looks not compared with the mocks

The conflict box and the popover of a removed thread were not rendered in a browser or window and compared with `prototypes/01-refused-comment-draft` and `02-reply-thread-gone` (variant A). Tests cover the elements, texts and stylesheet rules, not the rendering.

## Checklist

- D1 done: conflict state (alert, Select again, Cancel with "Discard this comment?"), fold, next box by each of the four ways carries the text, two waiting texts, per-document texts.
- D2 done: kept texts in the saved state (kept across the scroll snapshot, `scrollCore.ts`), box and popover reopen through locate, frames on a picture, conflict, folded and hidden states restored, answer between Save and reload, empty editor closes. Tests replace the page: a fresh page from the saved state.
- D3 done: popover whose thread is gone, thread back, thread without a place, Ctrl/Cmd+Alt+M over a typed reply asks "Discard this reply?".
- D4 done: hidden by the toolbar button and by `preview.showComments`.
- D5 done: new modules `commentDrafts`, `commentBoxView`, `commentEditorParts`, `commentReply`, `commentPopoverView` (all in `src/page/modules/`); `commentCompose.ts` 783 lines, `commentThreads.ts` 776; styles use theme variables.
- D6 done: `test/page/modules/commentKeptText.test.ts` (the "Typed text" items) and `test/page/runtimeCommentKeptText.test.ts` (the real `runtime.ts`: two page replacements, setting off and on), marked REVIEW-085. Not run on a base checkout: the first imports a module absent there, the second expects a locate message the base page never posts.

## Contract change

None.

## Page behaviour for the Inspector

- No answer to a locate within 15 s: the editor opens where it was, with Save enabled.
- A locate answer for an older render than the page's is asked once more.
- A reloaded page with no posted thread list waits 1 s after the answer before showing a reply's thread as removed.
- A list posted while `preview.showComments` is off (the host posts `[]`) does not mark threads as removed (`data-okf-show-comments`).

## Changed existing assertions

- `commentThreads.test.ts`, "T43 r2: a reply draft survives the threads being posted again while the thread exists": thread gone closed the popover; now the text stays with "This thread was removed. Your reply was not sent." (spec part 3).
- `commentThreadsUpdate.test.ts`, "an open popover keeps its draft and its Delete question when the threads are posted again": same change for the thread-gone step (text kept, alert, no Delete question).
- `test/core/preview/commentStyles.test.ts`: pinned length (35407 to 35809) and digests, for the new box and popover rules.

Harness only, no assertion changed: `commentCompose.test.ts` collects `previewCommentBox*` messages apart; `commentEditorBehaviour.test.ts` ignores them.

## Not done here

`implemented_in_files`, `tested_in_files` and `requirements/tiers/log.md` were not updated by this package (`just requirements-update` after all packages).
