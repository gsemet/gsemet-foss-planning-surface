# Save a comment without rendering the whole document again

## Goal

A reviewer who saves a comment in the preview waits 1.6 s on a 500 kB document and 5.7 s on a
2 MB one before the highlight shows (performance study `performance-analysis`, finding 3, measured
on `c0d08b2f`; limit 500 ms). The save edits only the comment text of the Markdown file, yet Studio
renders and patches the whole page again. After this change, a comment action that changes nothing
of the page but its comments shows its result without that render: the page is told what changed
and places the comment. The user sees the same page as today, sooner, and a large page is no longer
reloaded in full after a comment (answers: no visible change other than speed and the end of
unwanted page reloads).

Facts and figures come from the accepted study report
`changes/4-batch/3-done/592-performance-analysis/04-study-report.md` of the planning surface
(answers). This CR runs after the web embedding CRs (`embed-core`, `embed-page`, `embed-host`,
`make-the-studio-embeddable-in-a-web-appl`), which change the same session and page code: this
specification names behaviour and seams, not line numbers, and its change serves the web host as
well as VS Code (answers).

## What happens today

A comment action (create, reply, resolve, reopen, delete, retarget, and the first reply or state
change of a thread of `<name>.comments.json`, which moves it into the document) is handled by the
comments controller (`src/session/features/comments.ts`). It plans text edits of the thread's
markers and thread block (`src/core/comments/inFileThreads.ts`, `inFilePlacement.ts`,
`inFileMove.ts`) and applies them to the open document as one undo step (`editDocument`,
`src/session/features/documentComments.ts`). Then the ordinary path of any text change runs:

1. `HostEvents.onDocumentChanged` (`src/session/hostEvents.ts`) queues a render of the whole
   document in every preview of it (SwRS-MDOKFSTUDIO-LIFE-039).
2. The render result goes through `RenderingController` (`src/session/features/rendering.ts`):
   `planContentPatch` (`src/core/preview/contentPatch.ts`) parses the whole page with parse5 to plan
   a content patch (8.5 MB of HTML at 2 MB of Markdown), posts it and arms the 2 s fallback
   (`armContentPatchFallback`, `CONTENT_PATCH_ACK_TIMEOUT_MS` in
   `src/session/features/pageLoadState.ts`) that reloads the whole page when the page is slow to
   acknowledge (study finding 1).
3. The page morphs its whole content (`contentMorph.replace`), which removes every comment element,
   and places every thread again (known issue of SwRS-MDOKFSTUDIO-REVIEW-224).
4. The comments controller posts the thread list (`previewComments`, `post` and
   `postedDocumentThreads`), and the page places it (`setThreads`, `src/page/modules/commentThreads.ts`
   and `commentPlacements.ts`).

Study profile of one comment save on the 2 MB mix: host garbage collector 518 ms, unist visit
508 ms, comment anchoring 201 ms, parse5 about 520 ms; page `contentMorph.replace` 107 ms, layout
reads and the comment text walk.

What a comment action changes in the rendered page is narrow, by construction: a thread block
renders nothing, each marker renders as one empty hidden element that carries the thread ID
(`convertThreadMarkers`, `src/core/render/commentMarkers.ts`, SwRS-MDOKFSTUDIO-REVIEW-226), and the
placement of a new thread is accepted only when the page with the markers equals the page without
them, except for the marker elements, the source line numbers and the tab and radio ids that hold a
source line (`comparable` in `inFilePlacement.ts`). Lines added or removed by a thread block shift
the source line numbers of everything below it.

## Definition: a thread-only change

A change of the document is a **thread-only change** for a preview when all of these hold:

- it is the edit of one comment action, applied by the comments controller through `editDocument`
  (a typed edit, an undo, a redo, a block edit, a paste or a change from outside is never one);
- the preview shows that document, its page is loaded and ready for the stage it shows, and the
  text before the action is the text of that stage (`RenderStage.sourceText`): no other change is
  waiting to be rendered or being rendered for it;
- `markdownOkfSchemaStudio.preview.incrementalUpdates` is on (with it off every change loads the
  whole page today, and still does);
- the panel is visible (a hidden panel renders when it is shown, as today, SwRS-MDOKFSTUDIO-LIFE-039 S5);
- the rendered page of the new text, made by the preview's own render pipeline, would differ from
  the page shown only by: marker elements added or removed, the source line attributes
  (`data-line`, `data-end-line`, `data-single-line` and any other `data-…-line` the renderer
  writes) and the ids that hold a source line (`myst-tab-<n>`, `myst-tabpanel-<n>`,
  `myst-radio-group-<n>`, `myst-radio-<n>`), shifted by the lines the action added or removed; and
  the host knows, for each marker element added, where it goes in the page.

The host decides the last point without rendering the whole document. The rule it uses is the
coder's to design (for a create or a move, the placement check already rendered the text with the
markers; a reply, resolve, reopen or retarget changes only the thread block; a delete removes a
thread block and its markers). Whatever the rule, it says "not thread-only" whenever it cannot show
the equality, and the equivalence test (evidence E2) proves it on the real render pipeline, not on
`renderMyst` alone. Any change that is not thread-only takes today's path, unchanged.

## What changes

### 1. Core: recognise a thread-only change (`src/core/comments/`)

- A pure module beside the other thread modules (for example
  `src/core/comments/threadOnlyChange.ts`, no host API, no parser of the page), shared by the host
  and its tests. From the text before, the edits of the action and what the action's planning
  already knows (the thread ID, the kind of action, the placement's checked render for a create or
  a move), it returns either "not thread-only" or the update of the page:
  - the line map: from which source line, by how many lines, the numbers move (one or several
    ranges, as the edits of the action give them);
  - the marker elements to remove, by thread ID and side (`start`, `end`);
  - the marker elements to add: thread ID, side, element (`span` or `div`, as
    `convertThreadMarkers` makes it), and where it goes, named in the page's terms (the mapped
    block that holds it by its source line after the change, and the offset in that block's
    rendered text, or "before" / "after" that block for a marker on a line of its own). The coder
    chooses the exact form; the page must be able to place it without any other knowledge.
- The 800-line ratchet holds: `inFilePlacement.ts` and `comments.ts` are near it; new code goes to
  new modules.

### 2. Host: no render for a thread-only change (`src/session/`)

- The comments controller, when it applies a comment action, tells the session the change is a
  comment action and hands it the update of section 1 (the seam between `editDocument` and
  `HostEvents.onDocumentChanged`; `DocumentStore.isApplying` already tells the session that an edit
  is the extension's own).
- For each preview of the document for which the change is thread-only:
  - no render is queued for that change, no content patch is planned or posted, no fallback reload
    is armed, no page HTML is assigned;
  - the session records the new text as shown: the preview's stage gets the new text and revision
    (`sourceText`, `activeDocumentRevision`), and every record that describes the shown page stays
    true for it (the page HTML record the next content patch is planned from, the diagnostics and
    their lines in VS Code's Problems panel, the stage's source origins and anything else a later
    feature reads). The test of each is that it gives what it gives after a full render of the new
    text (E3);
  - it posts one message to the page with the update of section 1, the new revision and the thread
    list the comments controller would post: a new message type in `src/core/protocol/hostToPage.ts`
    (for example `previewThreadChange`), a render message like `previewComments` (`documentId`,
    `revision`, `requestId`), validated by the page as the other host messages are;
  - the other features that follow a document change do so as today, with the result a full render
    would give: scroll anchors (`shiftAnchorsForEdits`), the lines of the comments file's threads
    (`shiftForEdits`), the line marker, the incoming changes, the side-by-side baseline
    (`previewBaselineDiff`), the frontmatter, the history and the edit waits.
- For every other preview of the document (hidden, not ready, `incrementalUpdates` off, a render
  pending), the change renders as today. Previews of other documents that include this one render
  as today.
- Afterwards the host and the page agree on the shown revision: a selection, a comment, a block
  edit or a checkbox sent by the page after the update is not taken for a request of an older
  render (`handleCreate`'s `message.revision !== revision`, `STALE_REQUEST`).
- The next change that is not thread-only renders and patches as today, from the recorded stage,
  and the page it shows is the page a fresh render of that text shows.

### 3. Page: apply the update in place (`src/page/`)

- `src/page/features/hostHandlers.ts` handles the new message. In one task, before the next paint:
  - every source line attribute and every source-line id of the content is renumbered by the line
    map;
  - the marker elements named are removed and added;
  - the page's shown revision becomes the new one;
  - the threads are placed through `setThreads` (SwRS-MDOKFSTUDIO-REVIEW-224: only the elements of
    the threads that differ change; an open popover, its reply draft and its Delete question stay);
  - every feature that reads source lines after a content patch (the scroll map, the edit mode's
    handles and insert points, the table row handles, find, the structural navigation and the
    sticky headings) sees the new lines, with the same result as after a content patch of the new
    page; the page measures again only when SwRS-MDOKFSTUDIO-REVIEW-224 S4 says so or a line moved
    that a measure holds.
- The whole content is not morphed, and no comment element of an unchanged thread is removed.
- When the page cannot apply the update (a named block or marker is not found, an offset is outside
  the block's text, the revision is not the one it shows), it changes nothing and tells the host,
  which renders the current text as today (content patch or full load). This fallback is tested
  (E4) and leaves no page half updated.

### 4. Measures (`just perf-campaign`)

- Target (answers): the study's threshold for the journey this CR touches, "Save to highlight",
  500 ms median, on the 500 kB mix (1605 ms at the study).
- At 2 MB the study's figure is 5707 ms (mix) and 4312 ms (comments variant). This CR states its
  before and after there and does not promise the threshold: the page measure of every block
  (finding 4, `measure-only-the-blocks-near-the-viewport`) and the host's placement check remain.
- Before and after are measured with the campaign tools of `performance-report-and-tools`
  (`just perf-campaign`, with its document and journey parameters): the comment journey on the
  500 kB mix, the 2 MB mix and the 2 MB comments variant, 3 launches each, median, p95 and sample
  count, "before" at the base of the pull request, "after" at its head, on the same machine and
  load rule as the study (load under 20 % before each launch). Both tables go in the pull request
  body.
- No page reload during the comment journey in the "after" runs.
- No new blocking threshold in CI (answers). The existing CI KPI "comment creation"
  (`just ci-perf`, `just perf-kpi`) stays within its maximum; its "after" figure is reported.

### 5. Requirements, docs and changelog

- A new SwRS, created with `okfreq new` in the `review-annotations` scope, derived from
  `StRS-MDOKFSTUDIO-REVIEW-003`, stating that a comment action whose change is thread-only updates
  the shown page in place without a render of the document, with the same page as a render of the
  new text, and renders as before otherwise. Scenarios at least: S1 a reply, resolve or reopen;
  S2 a create and a move from the comments file; S3 a delete; S4 the same page as a render (the
  equivalence of E2); S5 the cases that render (pending change, `incrementalUpdates` off, hidden
  panel, an edit not of a comment action, a change the rule cannot show); S6 the page cannot apply
  the update; S7 the next request of the page is not stale. `@implements_req` at the classifier,
  the session's decision and the page handler; `@tests_req` at E1 to E4.
- SwRS-MDOKFSTUDIO-LIFE-039 ("Typing renders the new text…"): its description names the exception
  (a thread-only change of a comment action does not queue a render, see the new SwRS), with a
  scenario or a related-requirement line, as the okfreq guidelines say.
- SwRS-MDOKFSTUDIO-REVIEW-224: its known issue "A content patch or a new render removes every
  comment element and places every thread again" is reworded: still true for a content patch or a
  render, no longer for a comment action whose change is thread-only.
- `just requirements-update`; a dated entry in `requirements/tiers/log.md`.
- `CHANGELOG.md`, "Unreleased": one line that says saving, answering, resolving and deleting a
  comment no longer renders the whole document, with the before and after figures at 500 kB and
  2 MB, naming the CR and the pull request.
- No rendered syntax changes: the writing skill is not touched.

## Decisions of the grill

1. The source of facts and figures is the accepted study report (finding 3 and its profile).
   Sections "Goal", "What happens today", 4.
2. No visible behaviour change other than speed and the end of unwanted page reloads; a change of
   what the user sees or can do is a question, not a default. The definition of a thread-only
   change, sections 2 and 3 (same page as a render, fallback to today's path), E2.
3. The target is the study's threshold for the journeys touched (500 ms, "Save to highlight");
   where this item alone cannot reach it (2 MB), the figure to improve is stated and measured
   before and after with `just perf-campaign`. No new blocking threshold in CI. Section 4, E6.
4. The CR runs after the web embedding CRs and names behaviour and seams, not line numbers, and
   covers the web host as well as VS Code. Sections 1 to 3 live in `src/core`, `src/session` and
   `src/page`, which both hosts run; E5.
5. Priority P1, in the performance rework group with the other two P1 items and
   `edit-mode-restyle-after-a-live-update` and the measure of visible blocks (owner's "ok"),
   finalised and planned by the Chief of Staff.

## Out of scope

- The other findings of the study: the full reload after a block commit (finding 1,
  `stop-reloading-a-large-page-in-full-afte`), the cost of a source-editor keystroke and of patch
  planning (finding 2, `make-a-source-editor-keystroke-cheap-on-`), the measure of every block
  (finding 4), a patch whose cost follows the change (finding 5,
  `make-a-page-patch-cost-follow-the-change`), the diagrams drawn at load (finding 6), opening a
  block and the edit-mode toggle (findings 7, 8).
- The journeys "selection to Comment button" and "Comment button to compose box".
- An undo or a redo of a comment action, and any edit not made by a comment action: they render as
  today (see question 2).
- The comments file `<name>.comments.json`: its own writes (`removeFromFile`) render nothing today
  and are unchanged; only the move of one of its threads into the document is a comment action of
  this CR.
- The content and placement rules of threads, markers and thread blocks: unchanged.

## Evidence

- **E1, unit, the classifier** (`test/core/comments/`, in `just check`'s unit step): for each
  action (create on words of a paragraph, a heading, a list item, a table cell, an admonition line
  and a footnote; a create widened to its block, code, math, a diagram, a figure, a raw table; an
  image target and a code target; reply; resolve; reopen; retarget; delete of a thread Studio placed
  and of hand-written markers on a line of their own in a list item; a move from the comments
  file), the update returned (line map, markers added and removed); and "not thread-only" for an
  edit outside thread text, a text before that is not the shown text, and a change the rule cannot
  show.
- **E2, equivalence with a render** (runs in the simulated CI jobs): for every case of E1 that is
  thread-only, the page after the update, applied to the page of the text before, equals the page a
  content patch of a fresh render of the new text gives, both made by the session's real render
  pipeline on the memory host and compared in the page modules on the project's DOM test
  environment, as `test/page/modules/commentThreadsUpdate.test.ts` compares: elements, attributes
  (source lines and ids included), marker elements, highlights, badges, badged blocks, orphan box
  and text node boundaries, with comments shown and hidden. Fails on the previous code only through
  E3; E2 guards the equality.
- **E3, session** (`test/session/`, on the memory host, with the comments harness): after each
  thread-only action, `probe.renderedStages`, `probe.contentPatches` and `probe.htmlAssignments` do
  not grow, one update message is posted with the new revision, the stage holds the new text and
  revision, the diagnostics lines are those of a render; two previews of the document are both
  updated; then a typed edit renders and patches, and its page equals a fresh render's; a create
  sent by the page after the update with the new revision is not refused as of an older render.
  The cases of S5 render as today. This test fails on the previous code (a render is queued).
- **E4, page fallback** (`test/page/`): an update the page cannot apply changes nothing and asks
  the host to render; the host renders the current text (session test).
- **E5, web host**: one test through the web host of `embed-host` (`src/host-web/`, its Chromium
  tests under `test/host-web/`) that a reply in `readwrite` mode adds no render and shows the reply.
- **E6, measures**: the before and after tables of section 4 in the pull request body, the target
  met at 500 kB or the gap stated, no reload during the comment journey, the CI KPI "comment
  creation" within its maximum.
- **E7, gates**: `just check`, `just requirements-lint`, `just requirements-update`, `just preflight`
  (on Windows, its static and security stages; CI runs the rest), the existing comment tests and
  acceptance tests of the `review-annotations` group unchanged in intent.

## Questions for the Chief of Staff

1. **The placement check of a create.** Before a create is written, `planNewThread` renders the
   whole document twice on the host thread (before and after the markers, `renderMyst`) and reads
   it twice with markdown-it; this is likely part of the host's 2 MB profile and is not in the
   study's proposed change. If the fast path alone does not bring "Save to highlight" under 500 ms
   at 500 kB, may this CR also make that check cheaper without dropping any of it (for example,
   reuse the render of the shown text for the "before" page), or does it stay for another CR?
2. **Undo and redo.** An undo or a redo of a comment action is a change of comment text only, but
   not made by a comment action: this specification keeps it on today's path (a render). Confirm,
   or include it (the host would then need to show the equality for an edit whose markers it did
   not place).
3. **`preview.incrementalUpdates` off.** With the setting off, every change loads the whole page
   today; this specification keeps that for comment actions too, to change nothing visible.
   Confirm.
