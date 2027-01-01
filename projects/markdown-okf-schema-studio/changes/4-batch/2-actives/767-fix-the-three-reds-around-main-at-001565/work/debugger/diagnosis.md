# CR-767: diagnosis of the three reds at 001565767

cause: 1 = a press on a link blurs the open editor, the save moves or replaces the page before the click lands (product); 2 = the timing measure, not the tying (test helper); 3 = a second full page assigned while the first still loads, VS Code then never shows the second (product with VS Code).
open:
- not proved, "Red 1": which of its two mechanisms hit CI; whether toolbar Back/Forward have the same race.
- not proved, "Red 3": that CI's hidden frame came from the shared timer (inferred from the code and the frame dump); what asked for the second render.
- not proved, "Red 3": the proposed fix (not tried), its effect on existing host tests, and a page with slow resources.
- not proved: `just check` and the three jobs (no tracked file changed, nothing to check).

| red | run, job | product or test | cause | fix |
|---|---|---|---|---|
| 1 toolbar-navigation, preview-015-s1-link | 53169326633, 164647697366 | product | PROVEN (reproduced) | PROVEN (injected) |
| 2 static-windows-unit, C16 "many pages, JAR" | 53169511123, 164648199156 | test measure | PROVEN | PROVEN (probe) |
| 3 theme-zoom, preview-007-s2-reduced-motion | 53169563544, 164648376450 | product | mechanism PROVEN, its occurrence in CI UNVERIFIED | UNVERIFIED |

`<wt>` = the worktree, `<probes>` = `work/debugger/probes/` of this CR. Proof lines are in `evidence/red{1,2,3}-*.txt`.
The baseline heavy run 53172012543 was still running when read; it was not waited for. The failed runs' artifacts hold no screenshot or trace.

## Red 1: the link click is lost while an editor is open

Evidence: the step (`toolbar-navigation.acceptance.ts`, `keepsTheTextAndReturns`) types in an open editor, Ctrl-clicks the link to the otter page and waits for that page. CI ended on the trail page, text saved, editor gone, no navigation. The same flow split into press and release fails in the walk harness (`evidence/red1-held-click.txt`).

Cause: `mousedown` on the link takes the focus from the text box; the blur handler saves (`src/page/features/blockSourceEditor.ts:207-227`). Then one of:
- (a) the editor chrome leaves between press and release, the link moves up (340 to 295 px), `mouseup` lands on a paragraph and the click goes to `MAIN`. Deterministic with an unchanged editor, even with no hold.
- (b) the click lands, but `previewLink` carries the old revision and request while the host already staged the saved render: the message is "page-state" gated and dropped silently.
`flushOpenEditorsThen` (`src/page/runtime.ts:288`) is meant to order save then link, but the blur has already run before any click handler.

Smallest fix, in `installLinkNavigation` (`src/page/modules/linkNavigation.ts:97`): the press on a navigating link keeps the focus.

```ts
document.addEventListener("mousedown", (event) => {
  if (event.button > 1 || (event.button === 0 && editsInstead?.(event))) return;
  if (!document.querySelector("[data-sphinx-preview-block-editor]")) return;
  const link = event.target instanceof Element ? event.target.closest(selector) : undefined;
  if (link?.getAttribute("data-sphinx-preview-navigation")) event.preventDefault();
});
```

The click then fires, and `flushOpenEditorsThen` posts the save, then the link. The injected proof had neither the `editsInstead` line nor the editor line (Ctrl held and an editor open in every run, so both take the same branch). The editor line keeps link dragging and selection as they are when nothing is edited.

Test:
- unit, model `test/page/linkEditModeClick.test.ts`: with an editor open, `mousedown` on a navigation link is prevented; a plain press in edit mode is not.
- walk, beside "walk PREVIEW-015 S1" (`test/walks/preview.test.ts:546`): `mouse.down`, wait 150 ms, `mouse.up`; fails today on both typed and unchanged text.
- `@implements_req SwRS-MDOKFSTUDIO-EDIT-033` (S5), log entry, `just requirements-update`.

Reproduction (after `npm run compile` and `npm run bundle`, cwd `<wt>`; `STUDIO_HELD=0,20,150`, `STUDIO_FIX=1` for the fix):
`node --import ./scripts/register-myst-patches.mjs <probes>/held-click.js <wt>`

Same family, not probed: another button that posts a gated message while an editor is open (`previewHistoryGo` is "render" gated), and keyboard activation after Tab.

## Red 2: the MEASURE is wrong, the complexity is not

Evidence: idle, the reading time per unit goes from 1181 to 2132 ns over 64 times the size (garbage collection and cache, not a square): 8192 to 32768 is 5.0 times the time, limit 9. The test passes locally. With one core shared with a busy loop it fails with the CI signature (`evidence/red2-measure.txt`).

Cause: `assertLinearTime` (`test/shared/readingGrowth.ts`) keeps the minimum of up to 11 timings, not one sample, but compares a short reading with one four times longer. On a shared or sliced core a short reading fits in a free slice, so its minimum is clean; the long one never does, so its minimum keeps the load. The load also pushes the step over `SHORT_MS` (100 ms), where the ratio is checked. CI: 102 ms against 11 ms, 9.3 times. More samples or a larger base does not remove this.

Smallest fix, in the helper only: time the quarter input read four times in ONE timing, so both timings last as long for a linear reading and take the same load and collections. The claim stays: `full * 4 >= fourQuarters * MOST` fails, that is `full >= 9 x quarter`. `SHORT_MS`, `MOST`, `AGAIN` unchanged; no retry added. `proposed` in `<probes>/helper.js` is the code. The same helper serves `test/core/comments/plantUmlSourceCost.test.ts`.

Test: new `test/core/readingGrowth.test.ts`, with an optional clock `now` on `assertLinearTime` and the simulated time-sliced core of `helper.js fake`: a linear reading passes (refused today), a quadratic one is refused.

Reproduction: `node <probes>/growth.js <wt> JAR 5 131072`; `node <probes>/helper.js <wt> real 10` with it and `node <probes>/busy.js 150000` pinned to one core (`ProcessorAffinity = 1`); `node <probes>/helper.js <wt> fake`.

## Red 3: the second page stays hidden in the webview

Evidence: the host counted request 2 as shown (`waitForShownPreview` passed: its page ran and reported ready). The webview held two documents: request 1 visible, request 2 hidden, for more than 10 s. So at the first open the host assigned two full pages (a content patch makes no second frame).

Cause:
1. `showPreview` patches only a page that reported ready for the previous stage, with an unchanged context (`src/session/features/rendering.ts:324-376`). A second render that finishes before that report replaces `panel.html` again.
2. VS Code's webview (`pre/index.html`) keeps ONE `loadTimeout` for all frames. A first page slower than 200 ms to load is shown by that fallback. If its late `load` fires after the second frame armed its own timer, it cancels it and reports the first document; the second frame's `load` then finds no timer and nothing ever shows it (`evidence/red3-swap-race.txt`, reproduced 3 of 3; control passes).

Proof level: (2) PROVEN as behaviour of VS Code 1.151.0; CI used 1.151.1 (Linux), whose file was not read. That CI took this path is UNVERIFIED: it is the only way found in that code for a written frame to stay hidden past 200 ms, and it matches the dump. What asked for render 2 is UNVERIFIED (candidates: a theme change at window start, which also changes the context; a settings, editor or file event).

What the user would see (from the code, not run): the older page stays; its clicks are dropped (old request id) and host messages wait for the hidden frame (`pendingMessages`), so the preview looks frozen until the next full page.

Smallest fix (UNVERIFIED), in `Rendering.showPreview` before its second `isShowable` check (`rendering.ts:304`): when the panel is visible and the assigned runtime page has not reported (`page.assignedRequestId` set, `page.readyRequestId` and `page.patchedRequestId` unset), wait for that report; resolve it from `onReady`, and also from any other assignment and from dispose. The render then patches in place: one page, no swap. Bound the wait (a page whose script fails never reports) and then assign as today. The status page has no `assignedRequestId`, so the first render does not wait. This bound is a product fallback, not a longer test timeout.
Left over: a context change still assigns a full page, right after `ready`; `ready` is posted before `load`, so a page with slow resources keeps a narrow window.

Test: a host test (`test/host/firstRender.test.ts`, `hostHarness.ts`): open, send no `previewReady`, render again: `htmlAssignments` does not grow; send `previewReady` for request 1: a content patch is posted, still no new assignment; a page that never reports gets the full page after the bound. Requirement: SwRS-MDOKFSTUDIO-WORK-015 (a new scenario), log entry. The acceptance harness needs no change: it rightly refused a hidden frame.

Reproduction of the mechanism: `node <probes>/swap-race.js <wt> <VS Code>/resources/app/out/vs/workbench/contrib/webview/browser/pre/index.html`

## For the repair PR

Name red 3 as UNVERIFIED in CI, and red 1's mechanism (a) or (b) as unknown. A green heavy run proves little alone for 1 and 3 (both are races): the walk and the host test are the proof of the fix.
