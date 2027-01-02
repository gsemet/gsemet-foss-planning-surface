# CR-671 investigation (read only, from the code; no test or gate run)
Smallest change: one pure passage-following module in `src/core/comments/`; the host holds one old text and one outcome per open box and answers "where is it now"; the page keeps drafts in page state; the canvas server merges on conflict.
Questions for the user: none (Q8 and Q12 already approve the StRS sentences).
Risk R1: Refresh usually patches the page, so a reload test can pass with no restore code.
Risk R2: the scroll snapshot replaces the whole page state and would wipe the drafts.
Risk R3: reopening a box needs a host round trip, and an answer posted during a reload is lost.
Risk R4: the canvas one-second refresh can refuse a comment, or revert Copilot's edit if relaxed naively.
Risk R5: four source files sit too close to the 800-line limit to grow.
Risk R6: the toolbar Comments button neither reaches the comment box nor is excluded from "press outside".
Risk R7: the new messages change existing assertions and SwRS texts.
Risk R8: the specification is large for 3 rounds: all packages must land in round 1.

## Smallest change

1. `src/core/comments/followPassage.ts` (new, pure): (old text, new text, line range or selection) -> new range, `changed` or `doubtful`, by unchanged runs anchored on lines unique in both texts. The canvas merge uses it to place each hunk of (base -> sent) on the disk text. `lineHunks` is not usable for this.
2. Host: on box open the page names a box id and a revision; the host keeps a reference to that text (`preview.stage.sourceText`, or the document text at that revision), no copy. On Save: follow, then the existing planners (`planNewThread`, `placedTargetBlock`, `planImageThread`; code target positions recomputed with `findCodeTarget`). `previewCommentResult` gains `conflict`. `editDocument` replans a few times for create, reply, resolve, reopen, delete, not retarget or the chips reply. File errors are marked at the comments-file read and write and mapped to the fixed reasons; the raw error goes to the logger.
3. Page: one new draft module holding every kept text (comment, reply, state, box id, document id) in page state; box and popover become views of it.
4. Canvas: `CanvasDocument` remembers a bounded set of texts by version (every one served or received) and merges on a version mismatch; the client keeps naming the version of the text it holds.

## Files and entry points

| Area | Entry points (worktree-relative, with line count where it matters) |
| --- | --- |
| Host | `src/session/features/comments.ts` (777; `handleCreate` 663, `refuse` 497, `answer` 644, `moveToDocument` 587), `documentComments.ts` (`editDocument`, `DOCUMENT_CHANGED`), `imageComments.ts` (`planImageThread`), `textComments.ts` (retarget, unchanged), `src/core/comments/commentStore.ts` (`update` returns raw `error.message`) |
| Protocol | `src/core/protocol/hostToPage.ts` (793; result message at 346), `pageToHost.ts` (validators), `pageToHostMessages.ts`, `src/session/modeGate.ts`, `src/session/pageMessages.ts` (gate table and mode-refusal answer) |
| Page | `src/page/modules/commentCompose.ts` (661; `showBox`, `submit`, `result`, `dismiss`, `turnedOff`), `commentThreads.ts` (767; `placeAgain`, `visibilityChanged`, `pressOutside`), `commentsToggle.ts`, `imageDrawing.ts` (picture draft), `src/page/runtime.ts` (wiring, `beforeOpen`), `src/page/features/hostHandlers.ts`, `scrollCore.ts`, `src/core/preview/styles/reviewCommentStyles.ts` |
| Canvas | `src/node-services/copilotCanvas/document.ts` (`save`, `state`), `server.ts` (`save` route accepts exactly `text`, `version`), `files.ts` (`saveCanvasFile`, 409), `src/host-web/canvasClient.ts` (`onChange`, 1000 ms poll) |
| Web host | `src/host-web/webPanel.ts` (state kept up to 1,000,000 chars; maps picture `src` to placeholder addresses), `webStudio.ts` (`setText`, `setMode`, `refresh`) |

## Risks

### R1: Refresh usually patches the page
`patchAllowed` in `src/session/features/rendering.ts` does not read `forceNextResult`, so an ordinary Refresh patches content and a box on `document.body` simply stays. Full loads do happen: `preview.incrementalUpdates` off, a failed or late patch, a changed context, Reload Window, and a preview tab hidden then shown (the webview is not retained). Restore tests must force a full load and must fail on the base. The hidden tab is a page replacement while the preview is open, so it is in scope. The canvas header's Reload button disposes the Studio and is not in the specification's list: leave it.

### R2: page state is replaced by the scroll snapshot
`src/page/features/scrollCore.ts` (about lines 80-115) builds a new `PanelStateSnapshot` and calls `setState` / `setStateThrottled` with it; only listed keys are carried over. The draft key must be carried there. State writes are throttled (`pageHost.ts`), so test a reload right after the last keystroke.

### R3: the page cannot restore a box alone
The page has no source text. After a reload it must ask the host where the passage is (new message and answer: open, close, locate), including picture frames. A `previewCommentResult` posted while the page is reloading is lost and the new page has no `awaiting`: the host must keep the outcome per box or reply id until the page closes it, and give it with the locate answer. New messages also need: the two exhaustive tables of `modeGate` (`read`) and `pageMessages`, the TRUST-016 table, and `webPanel`'s placeholder mapping for any message carrying a picture `src` (EMBED-026). After a window reload the host has no old text: today's rule, then the conflict state.

### R4: canvas refresh
The poll sets the Studio `readonly` while it flushes, and `modeGate` then refuses `previewCommentCreate`; the compose Save button is not in `WRITE_CONTROL_SELECTORS`, so the press reaches the host. `setMode("limited")` flushes and closes block editors but still takes comments (no public API change). With comments then possible in the window, a change can be queued while `state` is fetched: `setText(fresh.text)` would drop it from the screen, and the queued save would carry the fresh version with an old-based text, reverting Copilot's edit. Check `pending === 0` synchronously just before `setText` (else skip this tick), and take the base version from the text the change was made on. After a merged save the response's version is the merged one: the client must keep the version of the text it sent until `setText` puts the merged text on screen. The journal's backup entry must record the version really replaced, not the one sent.

### R5: file size limits
`hostToPage.ts` 793, `comments.ts` 777, `commentThreads.ts` 767, `commentCompose.ts` 661 (limit 800, `scripts/check-file-sizes.mjs`). Split first: move the comment messages out of `hostToPage.ts`, the create flow out of `comments.ts`, drafts and the thread-gone state out of the two page modules.

### R6: hidden comments
`runtime.ts` passes the toolbar toggle only to `commentThreads`; `commentCompose.turnedOff()` reads only the setting. The outside-press handlers count `[data-sphinx-preview-comments-toggle]` as outside. Both need the change for part 4.

### R7: values derived from the changed messages
- Prefix `The comment was not saved:`: `test/session/documentComments.requirements.test.ts` lines 164, 253, 403, 532; `reviewReqComments.requirements.test.ts` 67; SwRS REVIEW-015 (line 119), REVIEW-048 (line 103). The page's no-reason fallback in `commentCompose.ts` 478 (REVIEW-013) is not this warning.
- `The document changed meanwhile. Try again.` stays for retarget, chips reply and the non-create actions; assertions on a refused create change: `test/integration/commentWrite.test.ts` 204, create cases in `codeTargetComments.test.ts`, `imageComments.test.ts`, the create rows of SwRS REVIEW-015 and REVIEW-048.
- Comments-file warning `...stays in <file>: <reason>`: `comments.ts` 612 (reason now mapped).
- `CommentKind` has no `reopen`: the warning prefix for reopen comes from `resolved: false`, the wire `kind` stays `resolve`.
The pull request names each changed assertion.

### R8: size
Part 1 to 5 plus docs and requirements. A package left for round 2 leaves one round to fix its findings.

## Coder packages (all in round 1; rounds 2 and 3 for findings)

| Order | Package | Owns |
| --- | --- | --- |
| 1 | A. Contract (alone, small) | `src/core/protocol/*`, `modeGate.ts`, `pageMessages.ts`, `webPanel.ts` mapping, the two new SwRS ids (`okfreq new`) so that markers have them |
| 1 | B. Passage following (parallel with A) | `src/core/comments/followPassage.ts`, `test/core/comments/` |
| 2 | C. Host | `src/session/features/` comment files (new `commentBoxes`, create flow, error mapping), `commentStore.ts`, `test/session/`, `test/host-web/` |
| 2 | D. Page | `src/page/`, `src/core/preview/styles/`, `test/page/` |
| 2 | E. Canvas (needs B) | `src/node-services/copilotCanvas/`, `src/host-web/canvasClient.ts`, `test/node-services/`, `test/embed/copilotCanvas.test.ts` |
| 3 | F. Real window, documents | new `test/integration/commentDraftWindow.ts` with its registration (`test/integration/trusted-suite.ts`, `test/shared/trustedParts.ts`, `test/shared/e2eGroups.ts`), `requirements/` (SwRS texts, StRS REVIEW-002, DELIV-006, log, `just requirements-update`), `docs/`, `skills/*/references/copilot-canvas.md`, glossary, `CHANGELOG.md` |

C, D and E share only the contract of A: a change to it goes back through the Driver. Each package writes the markers in its own files.

## Evidence plan

Kind: visible behaviour (box and popover states, messages) and what is written to disk. Scratch root `<work>/scratch/`; final captures in `work/verifier/evidence/`.

| Host | Before -> after | Technique | Scratch |
| --- | --- | --- | --- |
| VS Code, real window | outside write then Save: refused with a box that can only fail again -> saved on its passage; rewritten passage: alert, Select again, save; typed comment and reply across a forced full load and Refresh; read-only comments file: the plain delete message | `commentDraftWindow.ts` driving the webview with `test/integration/realInput/harness` (as `commentTitleWindow.ts`), targeted with `STUDIO_REAL_INPUT_SCENARIO=comment-draft npm run test:integration -- --trusted-only` (branch to add); it records the change events VS Code reports for the outside write (the specification's unchecked assumption); needs an unlocked screen | `scratch/vscode/` |
| Embedded | `setText` with the box open: refused -> saved, or conflict state | new test in `test/host-web/`, run on the base to see it fail | `scratch/embed/` |
| Copilot canvas | Copilot writes while the box is open or just before Save: draft and paused saving -> both kept, one notification; same line: draft as today | `test/node-services/copilotCanvas.test.ts` and `test/embed/copilotCanvas.test.ts` in Chromium (`just ci-embed` for the whole), `page.screenshot` | `scratch/canvas/` |
| All | typed-text states of part 2 to 4 | `test/page/modules/`; the table of part 1 in `test/core/comments/` and `test/session/` | - |
| Speed | time of Save, 2 MB with many threads, base vs head, with and without an outside change | same script on both, figures in the pull request | `scratch/perf/` |

- Look: refused box, reopened box and popover without its thread in VS Code dark, against variant A of both mocks. Crop to the preview frame: the window title and paths can hold the user name.
- Each new test is shown failing on the base. Gate: `just preflight` (on Windows it runs the static and security stages only). Real VS Code CI: `gh workflow run ci.yml --ref <branch> -f heavy=true` after the push, run linked in the pull request.
- Cannot be shown: the Copilot App's own UI (the Chromium bench only); how VS Code on macOS or Linux reports an outside write, beyond what the heavy CI run records; a real full disk or a file held by another program (injected errors in `test/session/`); that no document at all can place a comment wrongly (tables of cases only).
