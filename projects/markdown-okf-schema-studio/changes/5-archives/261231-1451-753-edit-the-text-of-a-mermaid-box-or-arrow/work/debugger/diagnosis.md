# CR-753: `acceptance (frontmatter-schema)` red, `fm-001-s2-changed-value` '3' !== '2'

cause: a timing race in code this CR does not touch. The properties table patch waits 300 ms; after a fast
  (warm) previous render the next render waits under that and wins. In CI this shows when the page was
  rendered twice on open (`before` = 2). Test premise and product margin, not the Mermaid label edit.
open:
- "Why the page rendered twice on open": hypothesis only (a late file event during the first render).
- "Does this branch make the second render more frequent": not excluded. 2 of 2 red here, 1 of 32 green
  runs elsewhere had it; CR-751, the base, never had a heavy run.
verdict: pre-existing race, can turn red on any branch; not a defect of the CR's behaviour.

## Reproduction

From the worktree root, compiled `out/` and Playwright Chromium present; no real VS Code:

    STUDIO_REQUIRE_CHROMIUM=1 node --import ./scripts/register-myst-patches.mjs <this folder>/probe-extra-render.cjs

Result (`evidence/fm-001-s2-extra-render.txt`): with one extra render before the edit, 3 of 3 give
`before=2 seen=3`, the CI's numbers. Without it, `1/1` in the cold process, then `1/2` twice once the
process is warm: the same race without any second render. This is the simulated host, on this machine.

## Cause

- `src/session/features/frontmatter.ts:94` `FRONTMATTER_DEBOUNCE_MS = 300`: the table patch.
- `src/core/render/buildQueue.ts:189` the render waits `2 x last render time`, from 40 to 1000 ms
  (`debounceMs: 40`, `src/session/sessionFactory.ts:123`).
- The test (`test/integration/acceptance/frontmatter-schema.acceptance.ts:105-134`) relies on
  `slowDocument` being slow to render. That holds for a cold first render only.
- Both red logs: `seen.render` 3, `before` 2, the mark kept (no reload). Jobs 163662915865 (38900e5)
  and 163921670096 (b6c4dc6).

## Is it this CR's diff

- `git diff 9108e58 b6c4dc6` leaves `frontmatter.ts`, `buildQueue.ts`, `hostEvents.ts`, `sessionFactory.ts`,
  `rendering.ts`, `pageDocument.ts`, `sharedRenders.ts` unchanged. CR-753 only adds one message handler
  on the session side; CR-751 changes PlantUML read checks, and the fixture has no diagram.
- 34 heavy runs read (main pushes and dispatches; 4 more lost to HTTP 502): 32 green, 2 red, both here.
  main 9108e58 and 5dcde80 green. Same VS Code 1.151.1 in the green and red logs compared.
- A second render on open predates this CR: green job 162029220496 (CR-717 branch, efc0202, 12-28)
  logged `render 2 before the edit and 2 ... then 3`.

## Hypothesis for the second render (not proved)

A file event on the fixture, written just before the open, arriving while the first render is pending:
`hostEvents.ts:106-128` then asks a second render (`needsRefresh` is true while nothing is shown yet).
The CI log records no event, so nothing confirms it. To test it: log `requestId` and the trigger of each
`refreshPreviewDocument` in a heavy run.

## Place to fix (not done)

- Test: `showsAChangedValueBeforeTheNextRender` (and its bench twin, `test/walks/frontmatter.test.ts`,
  "FM-001 S2") must not depend on render speed, e.g. hold the render, or a document slow enough warm.
- Product, if FM-001 S2 "before the next render" is meant as a guarantee: `frontmatter.ts:456` (the 300 ms
  wait) against the render debounce. Harmless for the writer: the value shows either way.
- It belongs in its own backlog bug; a rerun can pass, but 2 of 2 red at this branch gives no assurance.

## `acceptance (layout-width)` at b6c4dc6 (job 163921670225)

`preview-004-s1-wide-table` timed out waiting for the webview to appear (12.6 s); the next paths passed,
and the job was green at 38900e5 and on main 9108e58: the known flake, unrelated.
