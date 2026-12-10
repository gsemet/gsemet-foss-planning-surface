# CR-589 investigation: move or set the target of a comment on a code block

Worktree base: CR-588 branch (85cc9e4c, 622c5ebc). Read only; no code or test was run.
Paths are relative to the worktree.

## Smallest change

### Core and protocol

| File | Change |
|---|---|
| `src/core/comments/inFileFormat.ts` | export `serializeTarget` (private today) |
| `src/core/comments/inFileThreads.ts` | pure `planRetarget(source, thread, target)`: replace the `<target ...>` to `</target>` lines inside `thread.block`, else insert after the header line; keep the file's EOL |
| `src/core/protocol/pageToHostMessages.ts`, `pageToHost.ts` (about line 375) | `previewCommentRetarget {threadId, target}`: type, union, validator (`threadId` bounded and not empty, `isCodeTarget(target)`) |
| `src/session/pageMessages.ts` | gate `previewCommentRetarget: "comment"` |
| `src/core/protocol/hostToPage.ts` (`PostedCommentThread`), `src/page/modules/commentThreadData.ts` (`sanitize`) | one host-computed field saying what the page may offer (next section) |

### One eligibility rule, computed once

"Markers on their own lines" and "wraps the code block itself, not a container" cannot be read
reliably from the page DOM. Compute both in core and use the result for the host refusals and for
the posted field:

- own lines: `thread.starts[0].topLevel` and `thread.ends[0].topLevel` already exist
  (`inFileSource.ts`, `walk`). `topLevel` is false inside a list or an admonition too, so it is not
  the "own lines" test of a targeted thread in a container: those need a line-based test (the
  marker is alone on its line).
- code block itself: the only top-level block between the markers is one code block
  (`topLevelBlocks`: `code`, `directive:code`, `directive:code-block`, `directive:sourcecode`,
  `directive:code-cell`). The thread block comment must not count.

Trap: `parseThreadSource` collects `codes` only when a candidate body contains `<target`, and
`findTargets` fills `thread.codes` only for threads with a target. A whole-block thread (the "Set
target" case with no target) has no `codes`. The host check and the page both need them.

### Host

- `src/session/features/comments.ts`: `CommentKind` gains `"retarget"`, one `router.on`, a
  `handleRetarget` beside `handleReply`/`handleResolve` (about lines 618-690) through `answer` and
  `changeDocument`. It must not reuse `changeThread` for an unknown id: that says "the thread no
  longer exists.", the spec wants `DOCUMENT_CHANGED`.
- `src/session/features/documentComments.ts`: export what is needed; verify as `placedTargetBlock`
  does (apply the edits to the string, re-read, `thread.codes[block-1]`,
  `findCodeTarget(...).exact` at the sent position), refuse with `DOCUMENT_CHANGED` otherwise.
  Open edit, stale buffer, read-only and one undo step are already in `editDocument`.

### Page

- New `src/page/modules/codeRetarget.ts` for grips and "Set target" logic.
  `commentThreads.ts` (588 lines) and `commentCompose.ts` (623) have no room for both under the
  800-line ratchet; `session/features/comments.ts` is at 698.
- `commentThreads.ts`: add and remove grips in `open()`/`close()`; keep "last open thread" across
  the outside-press close (forget it when the selection collapses or another popover opens);
  `result()` handles `retarget`; same 15 s timeout pattern as `startAction`.
- `commentCompose.ts`: "Set target" beside the Comment button, driven by the existing
  `readSelection`/`showButton`/`follow`/`hideButton`.
- `commentPlacements.ts`: live highlight = `update` with the thread's `from`/`to` overridden; marks
  are re-wrapped, so re-point the popover's `openTarget`.
- `src/page/runtime.ts` (about lines 188-212): a `retarget` hook in the writable hooks (installed
  only when `commentsEnabled`). `src/page/features/hostHandlers.ts`: `retarget` results go to
  `commentThreads.result` (already the default path for non-create).
- The sent `block` rank is relative to the thread's markers, as `commentPlan.targeted` counts it,
  not `codeSelection.rankOf` (relative to the top-level element). `codeRank` and `codes` in
  `commentPlan.ts` are only collected when some thread has a target: widen for whole-block threads.
  Build the target with `codeTargetAt`; reuse `codePassage` (already refuses over 10 000,
  diagrams, two blocks).
- `src/core/preview/styles/reviewCommentStyles.ts`: grip and "Set target" styles.

Render (`src/core/render/`) does not change.

### Tests, requirements, docs

- `test/core/protocol/pageToHost.test.ts`; a core `planRetarget` test (CRLF, with and without an
  existing target, byte-for-byte elsewhere); `test/session/codeTargetComments.test.ts` (harness
  `commentHarness.ts`); `test/page/modules/commentCodeTargets.test.ts` plus a new page test file
  (`commentThreads.test.ts` is at 830 of 1500); `test/integration/commentWrite.test.ts`;
  `test/visual/scenarioDefinitions2.ts`, `scenarioIds.ts` (`LOCKS_BY_ID`).
- Requirements as in the spec: StRS-REVIEW-003 text and re-approval fields, new SwRS, updates of
  054, 218, 228, 230, 240, log entry, `just requirements-update`.
- `docs/user/review-comments.md`, `.agents/glossary/common.md`, one CHANGELOG line.

## Risks

- Grip elements sit inside `code`. Keep them empty so `textContent` (code copy, `codeText`,
  `offsetIn`, target positions) is unchanged. Name their attribute `data-okf-comment-*`: then
  `chromeMarks.isChromeProbe` already drops them from export and raw copy. An empty element splits
  text nodes: `sitsAt` wants one text node per mark and `unwrap` merges neighbours, so remove grips
  before `placements.update`. `pre` scrolls: a grip at column 1 or at a line end must not be
  clipped nor change line layout.
- Value derived from the highlight: the popover position and `openTarget` come from the mark
  elements; a drag replaces them.
- A click follows a drag released on the mark (and a drag-selection that starts and ends inside it):
  `intercept` toggles the popover closed. Suppress it.
- `pressOutside` (pointerdown and mousedown) must exclude grips and the "Set target" button, or the
  popover closes and a draft raises Discard/Keep editing. The same pointerdown that closes the
  popover collapses the old selection before the new one exists: "forget on collapse" must not fire
  then.
- The Discard question focuses Keep editing while the user is still drag-selecting: check in
  Chromium that the selection survives.
- "Set target" refused while the popover is closed needs a place for its alert.
- Escape: cancel the drag before the keydown that closes the popover.
- A re-post of threads (any render) during a drag or while awaiting the answer: `place()` closes
  and reopens; cancel the drag, drop the override.
- Edit mode: pointer and click on a code block have their own handlers (`pageInput.ts`,
  `editMode.ts`); grips must stop propagation.
- Performance: the eligibility field adds work (extra block parse, `codes` for whole-block threads)
  on each post of the threads; SwRS 223/224/231 measure it. Compute only when a thread can use it.
- `JSON.stringify(threads)` dedupes posts: the new field changes it once, harmless.

## Questions only the user can answer

None. The spec and answers 1-32 settle the behaviour.

## Evidence plan

Kind: UI behaviour change plus a stored-file write. Rule:
`.agents/guidelines/pull-request.guidelines.md` ("Deliverables", Impacts, "Screenshots in the PR"):
before/after screenshots from targeted visual scenarios, light and dark where themes matter, kept
in `work/verifier/evidence/`.

| Shows | Before (base, CR-588) | After |
|---|---|---|
| grips: popover of `t_visual05` open (fixture `45-review-threads`) | highlight, popover, no grip | two grips |
| "Set target": passage selected in a code block, `t_visual06` ("Target not found") popover open | Comment button only | Comment and Set target |
| drag in progress (`drag` page action with `hold: true`) | no equivalent | highlight at the new end |

- Capture: `npm run visual:render`, then `capture.py --scenario <id>` (the `v40`/`v41` scenarios
  already exist on the base; the new ones are replayed there for "before").
- Stored file: the thread block before and after a retarget, only `<target>` lines differing, from
  the session test, and from `test/integration/commentWrite.test.ts` in the CI heavy run
  (`gh workflow run ci.yml --ref <branch> -f heavy=true`).
- Cannot be shown by a still: the live follow of a drag over time and Escape cancel; tests cover
  them.
