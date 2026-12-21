# Investigation CR-652: a new comment never breaks the thread before it

Smallest change (4 edits in `src/core/comments/`, no new file):
1. `inlinePlaces()` (inFilePlacement.ts): a start whose line before (also after climbing out of a container) is a line of a thread block returns no inline place there, so `attempts()` falls to the `block` start place (own line before the block, unspaced first).
2. `planNewThread()`: in the loop, compare `read.threads` with `threads` for every id but `thread.id` (block text, messages and ids, order, text between markers, resolved, reason); on a difference `continue`. One choke point serves create, text move, image and moves from the comments file.
3. `walk()` (inFileSource.ts): `alone` becomes "the probe is the opening of one of the real comments of a top-level html node that holds comments only" (reuse `commentsOnly`).
4. `planDelete()` (inFileThreads.ts): block removal when only markers follow `-->` on the line must not leave a blank line.
open: none. Risks: R1 nested probe, R2 deletion blank line, R3 nested-first-word, R4 cache, R5 file size.

## Files and entry points
- `src/core/comments/inFilePlacement.ts` (670 lines, limit 800): `inlinePlaces` (l.349), `previousText` (l.125), `attempts` (l.434), `planNewThread` (l.538; the guard `read.threads.length !== threads.length + 1` at l.644; `threads` is read at l.547, with `block`, `starts`, `ends`, `reason`). A thread-block line set = lines of each `threads[i].block` (`lineOf(scan, block.start..end-1)`); pass it into `inlinePlaces`. Also the case `closed` (node.closeLine === previous) and the `openingAt` climb (l.388-396) must test the line they pick.
- Callers of `planNewThread`: `inFileMove.ts:102` (comments file into document), `inFileTextMove.ts:77` (moves markers on `bare` source: the moved thread is excluded by id), `session/features/comments.ts:680,691`, `imageComments.ts:112`. No caller change needed.
- `src/core/comments/inFileSource.ts`: `walk()` l.147-157 (`alone`), `commentsOnly()` l.84, `parseThreadSource` l.318. `readThreads` (inFileThreads.ts l.226) takes `topLevel` from `seen`; `editableThread` l.261 follows from `reason`.
- `inFileThreads.ts`: `planDelete` l.316, `planCreate` l.414 (block place: marker + eol, plus a blank line if `spaced`), `blockOffset` l.383.
- Tests: `test/core/comments/inFilePlacement.test.ts` (971 lines), `inFileThreads.test.ts`, `inFileRepair.test.ts`, `inFileTextMove.test.ts`, `commentEditing.test.ts`, `test/session/documentComments.requirements.test.ts` (582), `commentRepairOnSave` (grep found no file or name under `test/` or `src/`: ask or search the session folder; evidence item 8 may name a test that does not exist yet). Real window: `test/integration/commentWrite.test.ts`, `commentAnchors.test.ts`, `reviewComments.test.ts`.
- Requirements: `requirements/tiers/swrs/review/SwRS-MDOKFSTUDIO-REVIEW-045.md` (S1 reads back, S4 refusal, S5 refusals), `-046.md` (S1 inline markers l.76, S3 several blocks l.138, S5 l.160), `-048.md` (S2 l.69, S3 delete l.81); `requirements/tiers/log.md`; then `just requirements-update`.
- Docs: `docs/user/review-comments.md` l.62-67 (paragraph "where markers go"); skill `skills/writing-for-markdown-okf-schema-studio/SKILL.md` l.147 and `references/examples.md` l.249-258 (add two threads in a row example); CFM `docs/cfm/0.1/index.md` l.242 ("the start marker goes at the end of the line before"): one clarifying sentence (see question 2 of the spec, CoS).

## Risks
- R1 (section 3): the probe is put after `<!--` of every candidate found by `findThreadComments`, also those inside another comment. Count a probe as top level only when it sits at offset 4 of a real comment segment of the node value (split the value into `<!--...-->` segments first), else a marker typed inside a message could be read as a thread.
- R2 (section 4): `planDelete` with a block followed on its line by a marker takes the `!wholeLines` branch (inline removal, leaves an empty line and the blank line before). Deleting 1st then 2nd leaves one extra blank line; the reverse order is fine. Also a marker line followed by a blank line (the `spaced: true` block place) leaves one blank. Prefer unspaced first in `attempts` (already first); the spaced form needs a cleanup in `planDelete`.
- R3: `nested-first-word` changes `inlinePlaces()` and the S1 table too: rebase on whichever lands first.
- R4: `readThreadSource` caches by text (`recentReads`, clone) and `heldPages`: the new preservation check reuses `read` already computed, so no extra parse.
- R5: `inFilePlacement.ts` +about 40 lines: still under 800; put the thread comparison in `inFileThreads.ts` or a new small module if over.
- R6: "the text between its markers" must be compared as text, while an inline marker of the new thread may fall in that text only if it is the new one; check ids other than the new one only.
- A placement with an own-line start before a block whose line before is a thread block: confirm the page stays equal (an html comment line before a `>` quote/list item does not change the render; check by the existing page compare).

## Questions only the user can answer
none. (The two questions of the spec are for the Chief of Staff.)

## Evidence plan
Kind: behaviour fix with a visible effect (threads stay under their passages, no "Orphaned comments").
- Before/after: unit and session tests listed in the spec (items 1-8), each red on `66d7ea18`: run the new tests against the old source first (`npx vitest`/the project's runner for `test/core/comments`), LF and CRLF.
- Real window (item 9, blocking): VS Code extension window on Windows. CONTRIBUTING l.44: real windows open on Windows, need an unlocked desktop, one window at a time; `STUDIO_VSCODE_EXECUTABLE` names a `Code.exe`; `npm run test:integration` has known Windows failures, so run one named scenario. Plan: a scenario in `test/integration/` in the `review-annotations` group (pattern of `commentWrite.test.ts`: `sendPreviewMessageForTests`, `getActivePreviewForTests`) playing the reproduction, with captures registered in `test/shared/captureRegistry.ts` and taken under `out/reports/e2e/screenshots/`; show before (head `66d7ea18`, Orphaned comments) and after. Pictures must not show the username or the home folder: use a workspace under a neutral folder and crop or use a clip of the page (`clip: "window"` only if the title bar is clean). Run `just ci-acceptance review-annotations` or `npm run test:acceptance -- --group review-annotations` if acceptance has such a group (only `trust-security` files exist under `test/integration/acceptance/`, so a new acceptance file may be needed).
- Cannot be shown: the Copilot canvas (checked on macOS only, not runnable here); a CI Linux real window (CI does it on push to main). The hand-back names the kind of window and the commit.
