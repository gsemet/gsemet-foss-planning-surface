# CR-712 diagnosis: CI run 52252968804, job integration (2), no link tooltip
cause: PRODUCT, met by a test that does not wait. A re-patch of the properties table
removes the focused link: focus falls to the page body, the tooltip closes and nothing reopens it.
The step Tabs to the link while the re-check of its own revert is still on the way.
also proven: a second product bug: Tab to a link below the fold, the tooltip closes at once (not this CI failure).
open: "Not proved"

## Reproduction
From the worktree at 6d15ea31, after `npm run compile` and `npm run bundle` (real session, built
page, Chromium, memory ports):

    node --import ./scripts/register-myst-patches.mjs --test --test-concurrency=1 --test-reporter=spec <CR folder>/work/debugger/probe.test.js <CR folder>/work/debugger/probe-timing.test.js

Output: `<CR folder>/evidence/debugger-probes.txt`. The probes log state and assert nothing: their
"pass" means only that they ran. Probe C is void (its link was not below the fold); E replaces it.

## Evidence
- A: link focused, tooltip open; another link's value changes, the table is posted again:
  focus BODY, 0 tooltips. The focused link itself did not change.
- F (and B): the same after a body-only edit (content patch): tooltip removed, table replaced, focus BODY.
- D: the CI step's order (change the value, revert, wait for any `valid` link, Tab at once). The wait
  passes on the old table; Tab lands on the link while `pending` (81 ms); the resolved table replaces
  it (225 ms): focus BODY, no tooltip, for good. This is the CI symptom.
- CI log: tooltip wait began about 08:20:45.9 (30 s before the failure at 08:21:15.9); the last link
  scan of the preview (the revert's re-check) is at that same moment.
- Attempt 2 of the run: `integration (2)` success on the same head. Timing, not a fixed cause.
- Not the swap code of f6bbf409: `applyPropertiesMarkup` already replaced the section before it.

## Second bug (E)
Link at y=1162 in a 400 px window: Tab focuses it, tooltip added at 116 ms, removed at 126 ms by the
scroll that the focus itself caused (`scroll 973`). Focus stays, no tooltip.
FM-016 S7 is broken. S8 lists no closing on a table re-check either.

## Place to fix
1. `src/page/features/frontmatterEditor.ts` `applyPropertiesMarkup` (line 50) and
   `src/page/features/contentPatch.ts` (tooltip closed at line 89): keep the focused frontmatter link
   across both swaps, one helper in the manner of `keepRadioFocus` (contentPatch.ts lines 71, 169).
   Find it again by `data-okf-field` and its position in the field; `focus({ preventScroll: true })`.
   `focusin` then reopens the tooltip; a `pending` link gets it at the next table.
2. `src/page/features/linkTooltip.ts`: the focus's own scroll must not close the tooltip
   (for example, open it on focus one animation frame later, after the scroll event).
3. `test/integration/previewEditing.test.ts` `stepImplementationLink`: after the revert and save,
   wait on the page for the `valid` link that reads `links/internal.md` under the current request id,
   before the Tab. This alone would turn CI green and leave the product bug.

Regression checks to add (walk or page test): focus and tooltip kept after A and after F; tooltip
shown after E.

## Not proved
The run itself: no focus or DOM state was captured at the failure. Proved are the mechanism, in the
bench, and a matching order in the CI log. The integration test was not run locally, and no fix was
tried. `just check` was not run: no file of the worktree changed.
