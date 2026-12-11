# Stop reloading a large page in full after a block commit

## Goal

On a large document, committing a block edit (or typing in the source editor) sends the page a
content patch. When the page needs more than 2 s to apply it and report ready, the host gives up and
assigns the whole page document again: the reader waits for a second full load, and a block editor
opened in the meantime is destroyed. The performance study CR-592 (finding 1 of its
`04-study-report.md`, measured on `c0d08b2f`) saw it on the 2 MB mixed document: patch posted at
1958 ms, full reload at 4014 ms, page ready at 5442 ms, shown at 6135 ms, where a commit whose patch
took under 2 s showed at 3515 ms. It also made the first three 2 MB editing launches fail their
typing and live journeys.

After this change, a page that is alive and applying a patch is never reloaded for being slow. The
full reload stays for the cases it exists for: a page that never received the patch, refused it, or
failed while applying it. Nothing else the user sees or can do changes (02-answers: "No visible
behaviour change other than speed, and the end of unwanted page reloads").

This CR runs after the web embedding CRs (CR-594 to CR-597), which change the same session and page
code. This specification names behaviour and seams (functions, messages, files), not line numbers,
and the change covers the web host as well as VS Code (02-answers).

## Where the time goes today (read at `170f3d3d`)

- `src/session/features/rendering.ts` (`updatePreview` path): when a render can be patched, the host
  calls `postContentPatch` then `armContentPatchFallback(preview, result.stage)`.
- `src/session/features/pageDocument.ts`, `armContentPatchFallback`: after
  `CONTENT_PATCH_ACK_TIMEOUT_MS` (`src/session/features/pageLoadState.ts`, 2 000 ms), if the page has
  not reported ready for that stage (`page.readyRequestId`), it calls `freshNonceRecord` and
  `assignWebviewHtml` with the whole html.
- `src/session/pageMessages.ts`, `handlePageState`: a `previewReady` for an earlier request of a patch
  chain re-arms the 2 s wait for the newest stage (SwRS-MDOKFSTUDIO-LIFE-071, S6).
- `src/page/features/hostHandlers.ts` hands `previewContentPatch` to
  `src/page/features/contentPatch.ts`, `applyContentPatch`, which runs in one synchronous task: close
  editors, `contentMorph.replace`, `initializeContent` (it measures every mapped block through
  `rt.scroll.measure()`), then `postPreviewReady()`. On the 2 MB page this task alone can exceed 2 s
  (study profile: `getBoundingClientRect` 1.7 s, style recalculation 1.7 s, layout 1.1 s in the
  editing journeys). The host hears nothing from the page until it ends.
- A patch the page's host message filter refuses (`src/core/protocol/hostToPage.ts`, addressing
  `"render"`: identifiers that do not match) is dropped without a word; an exception inside
  `applyContentPatch` is not caught (`src/page/hostMessages.ts`), so no ready follows. In both cases
  the 2 s fallback is today the only recovery.

## What changes

The request proposes two mechanisms and the answers do not choose. This specification is written for
the first one, pending question Q1: the page acknowledges the receipt of a patch apart from its
completion. The second one (scaling the wait with the page size) is not used unless Q1 says so.

### 1. Protocol: two page-to-host messages

In `src/core/protocol/pageToHostMessages.ts` and `src/core/protocol/pageToHost.ts` (the three steps
its header comment lists), two page-state messages, addressed like `previewReady` (document id,
revision and request id of the render the patch moves the page to, that is `message.next`):

- `previewContentPatchReceived`: the page accepted a content patch and starts applying it.
- `previewContentPatchFailed`: applying an accepted content patch threw; the page is in an unknown
  state.

Both carry no other field. Their validators bound them as every page-state message is bounded. Their
gate in `PAGE_MESSAGE_GATES` (`src/session/pageMessages.ts`) is `"page-state"`. If the web host's
table of page-to-host messages that may write (CR-596, `src/session/pageMessages.ts`) is on `main`,
both are classified as messages that do not write. The names may change in review; the glossary
(`.agents/glossary/common.md`) gets an entry for the receipt next to "Content patch".

### 2. Page: say the patch arrived, and say when it failed

In `src/page/features/contentPatch.ts`, `applyContentPatch`, after the content container was found
(the filter already accepted the message):

- first, before any other work, post `previewContentPatchReceived` with the identifiers of
  `message.next`;
- run the rest as today; if it throws, post `previewContentPatchFailed` with the same identifiers,
  then let the error go on as today (it is still logged as an uncaught error of the page).

A patch the filter refuses, or a page without its content container, posts neither (the host's wait
of section 3 still covers it). Nothing the user sees changes in the page.

### 3. Host: wait for the receipt, not for the whole work

In `src/session/features/pageDocument.ts`, `src/session/features/pageLoadState.ts` and
`src/session/pageMessages.ts`:

- The 2 s wait (`CONTENT_PATCH_ACK_TIMEOUT_MS`, unchanged value) now covers only the delivery: armed
  when a patch is posted, as today, it is cleared when the page reports
  `previewContentPatchReceived` for the newest posted stage. `PageLoadState` records that receipt
  (for example `receivedRequestId`), cleared with the other fields when a new document is assigned.
- While the page has acknowledged the newest patch and not yet reported ready for it, no timer runs
  and the host never assigns the document for slowness.
- A receipt for an earlier patch of a chain proves the page alive and working through the chain: the
  2 s wait for the newest patch restarts from then, as a ready report for an earlier patch already
  does (LIFE-071 S6). The page handles messages in order, so the newest patch's receipt can only come
  after the earlier patches are applied; the wait therefore restarts again on each later receipt and
  on each ready report of the chain, never running while the page is inside a patch it acknowledged.
- `previewContentPatchFailed` for the newest stage (or an earlier one of its chain) loads the full
  document at once, as the timer does today (`freshNonceRecord`, then `assignWebviewHtml`).
- A page that never acknowledges the newest patch within 2 s (lost message, refused patch, page that
  was destroyed) gets the full document as today. `reportsReloadedDocument` (LIFE-071 S7) is
  unchanged.
- `previewReady` for the newest stage clears everything as today.

The edit lock is untouched: the page that applied the patch reports ready with `blockEditOpen` as
today, so an editor the user opened during a slow patch stays open and the host keeps holding later
renders for it (STAB-03).

### 4. Both hosts

The change lives in `src/core/protocol`, `src/page` and `src/session`, which the VS Code host
(`src/host-vscode/`) and the web host (`src/host-web/`, CR-596) share. No host-specific code is
expected; if the web host's frame transport filters page message types by a list of its own, the two
types are added to it.

### 5. Measuring the journeys with `just perf-campaign`

`just perf-campaign` (CR-593) reports, for the block commit journey and the source-editor live
keystroke journey, the number of full page document assignments during the journey (the
`htmlAssignments` count of the preview probe, `src/host-vscode/testHooks.ts`, before and after each
measured gesture), in the JSON and the Markdown reports, next to the timings. A count above zero is
information, never a failure (02-answers: no new blocking threshold).

### 6. Requirements and documents

- SwRS-MDOKFSTUDIO-LIFE-071 (`requirements/tiers/swrs/lifecycle-sync/`): scenario S6 is renamed (for
  example "The wait of 2 seconds for a patch to reach the page") and its rows become: a patch the
  page never acknowledges loads the full document after 2000 ms; a page that acknowledges the patch
  in time keeps its document however long it takes to report ready; a receipt or a ready report for
  an earlier patch of a chain restarts the 2 s wait for the newest; a failure report loads the full
  document at once; a ready report for the newest stage clears the wait. Its verification notes name
  the new tests. No new requirement id (`just requirements-ids-check`). The page side of the receipt
  goes in the same requirement, with `@implements_req` on `applyContentPatch` and the host handlers.
- StRS-MDOKFSTUDIO-LIFE-005 is not changed: "A page that does not answer an update in time gets the
  whole page" stays true.
- `requirements/tiers/log.md`: a dated entry; `just requirements-update`.
- `CHANGELOG.md`, "Unreleased": one `fix:` line in the file's wording (a large page is no longer
  reloaded in full when it takes more than 2 s to apply an update, and an editor opened meanwhile
  stays open), naming the CR and the PR. Per the owner's rule on performance fixes, the release
  notes of the next version give it a highlight with the figures of E5.
- The writing skill is not touched (no rendered syntax changes).

## Decisions of the grill (02-answers, 2026-12-11)

1. The owner approved this item in the performance rework group and let the Chief of Staff finalize
   and plan it. Applied: this specification.
2. Source of facts and figures: the accepted study report of CR-592. Applied: Goal and "Where the
   time goes", figures quoted from it.
3. No visible behaviour change other than speed and the end of unwanted page reloads; a change of
   what the user sees or can do is a question. Applied: sections 2 and 3 change no rendering, no
   message shown, no control; the only user-visible effect is the reload that no longer happens.
4. The target is the study's threshold for the journeys this item touches; where this item alone
   cannot reach it, the figure to improve and its before/after measure with `just perf-campaign`;
   no new blocking threshold in CI. Applied: section 5 and evidence E5; the block commit limit of
   500 ms is not reachable by this item alone (the commit itself costs 5.1 s median at 2 MB,
   findings 2 and 5 of the study), so the figures to improve are the commit p95 and the reload
   count.
5. Runs after CR-594 to CR-597; names behaviour and seams, not line numbers; covers the web host as
   well as VS Code. Applied: section 4, and this document cites functions and files only.

## Out of scope

- Making the patch itself cheaper on a large page (host analysis, morph, measuring every block,
  restyle): study findings 2, 4, 5 and 7, their own inbox items.
- The slow edit-mode toggle after several commits (finding 8, its own item).
- A different value of `CONTENT_PATCH_ACK_TIMEOUT_MS`, or a wait scaled with the page size (Q1).
- An immediate full reload when the page refuses a patch (it still waits 2 s, as today).
- A CI threshold on any of these figures.

## Evidence

- E1, host, fake timers (`test/host/previewTiming.test.ts`, beside the existing LIFE-071 S6 tests,
  carrying `@tests_req SwRS-MDOKFSTUDIO-LIFE-071#S6`):
  - a patched page that acknowledges the patch at 1 999 ms and reports ready at 10 000 ms keeps its
    document: no assignment (this test fails on the code before the change, constitution section 3);
  - a patch never acknowledged gets the full document at 2 000 ms and not at 1 999 ms (the existing
    test, unchanged);
  - a chain: receipt of the first patch, the second never acknowledged, gets the full document 2 000
    ms after the last receipt or ready report of the chain and not before;
  - a failure report for the newest stage assigns the full document at once, with a fresh nonce;
  - a receipt for a stage that is not the current one's chain (another document) changes nothing.
- E2, page (`test/page/runtimeContentPatch.test.ts`): an accepted patch posts
  `previewContentPatchReceived` with the `next` identifiers before `previewReady`; a patch the filter
  refuses posts neither; a patch whose apply throws (a stubbed part that throws) posts
  `previewContentPatchFailed` and no `previewReady`.
- E3, protocol (`test/core/protocol/`, the existing page-to-host validator tests): both messages pass
  with valid identifiers and are refused with a malformed or oversized field; the gate table and, if
  present, the web host's write classification hold both types (their exhaustiveness checks compile).
- E4, web host: if CR-596 brings a host test harness for `src/host-web/`, one test there posts a
  patch to a page that acknowledges it and reports ready after more than 2 s, and asserts no
  document reload; otherwise E1 covers it, since the session code is shared (said in the PR body).
- E5, before and after, `just perf-campaign` on the Windows PC (screen unlocked, load under 20 % as
  the study did), the 2 MB mixed document, the block commit journey and the source-editor live
  keystroke journey, 3 launches each:
  - before: at the PR's base commit, median, p95 and sample count of both journeys (the reload count
    of section 5 does not exist there; the PR body says so and quotes the study's diagnosis instead);
  - after: at the PR head, the same figures and a reload count of 0 for both journeys, every launch
    completing both journeys;
  - both Markdown summaries quoted in the PR body, without home paths. Target: zero reloads; the
    commit p95 lower than before (the study's was 35 493 ms); the 500 ms limit is reported, not
    required.
- E6, gates: `just check` passes, `just preflight` passes (on Windows its static and security
  stages; the CI runs the others), `just requirements-update` leaves no diff, okfreq validate with
  `--check-links` passes.

## Questions for the Chief of Staff

- Q1, mechanism: the request offers "acknowledge the receipt of a patch apart from its completion, or
  scale the wait with the page size". This specification takes only the receipt, and keeps the 2 s
  wait for the delivery. If the 2 MB measure (E5) shows that the receipt itself can arrive after
  2 s (page still busy with earlier work, or the 8.5 MB message slow to deliver), should the coder
  also scale the delivery wait with the patch size, or report the figure and stop?
- Q2, a page that acknowledged a patch and then hangs without throwing: with this design it is never
  reloaded for slowness. Is that acceptable, or should a long guard (a value to give) still load the
  full document after the receipt?
- Q3, the reload count added to `just perf-campaign` (section 5): it is the measure of "the end of
  unwanted page reloads". Is extending CR-593's command in this CR acceptable, or should the count be
  read only from the probe in a one-off script quoted in the PR body?
