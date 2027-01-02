# Diagnosis: stress `find-in-preview`, "Frame was detached" (run 53008891218, job 164133452790)

Cause: test defect. `test/integration/findInPreview.test.ts` reads a webview frame that can be replaced, and
`waitFor` rethrows what the predicate throws instead of polling again. Not caused by this branch.
Not proved (see "Product or test"): what replaces the frame, and that the product loads the page only once.
Not proved (see "Where it fails"): which exact `locator("html").getAttribute` line threw.
Not reproduced locally (no real VS Code, as ordered); the fix is untested.

## Evidence

- Log `../ci-53008891218-stress1.log`: round 1 passes, round 2 fails with `locator.getAttribute: Frame was
  detached`, `waiting for locator('html')`. The stack stops at `runStress`, so no test line.
- Same failure on CR-753: run 52963627496, job 163982268389, round 3 (rounds 1 and 2 pass). That branch has
  none of this branch's diff.
- Reproduction is CI only: heavy `ci.yml`, job `stress (1)`, intermittent.

## Where it fails

- Focus trail: three webviews are mounted in the scenario (cream notes, zebras, dark). The failure comes within
  about 0.5 s of the third one (-570 ms; CR-753: -504 ms), so in or just after `openPreview("dark", ...)`.
- `openPreview` predicate: `.catch` covers `liveFrame(page)` only, not the `getAttribute` that follows.
- `focusPageWithoutEdit` and `findFromBlockEditor` also read `live.locator("html")` outside any retry.
- `liveFrame` already says "the page may re-render between steps" and tolerates a detach while probing; the
  frame it returns can still detach before the next call.

## Product or test

- `themeChanged` is a message to the page (`viewState.ts`, `notifyTheme`), not a new document.
- The only assignment of a session's document is `PageDocument.assignWebviewHtml`; status pages have no
  `#sphinx-myst-preview-content`, so `liveFrame` does not pick them.
- A VS Code webview puts a new document in a new inner frame and removes the old one (platform behaviour, from
  knowledge, not read here). Whether a second assignment happens at open is not shown by the log.
- To settle it without a product change: print `htmlAssignments` (already in the test hooks' probe) in
  `pageState`. More than 1 for a freshly opened preview would be worth a product look.

## Main

- Scenario and helper are identical on `origin/main` (`2ea73b866`); this branch does not touch the file.
- `main` runs 53008916546, 53000327906 and 52984961041: `stress (1)` and `stress (2)` passed. No stress job is
  among the failed jobs of the six latest red `main` runs looked at. So: present on `main`, seen there never
  in those runs.

## holdRenders hook: inert here

- `startUnlessHeld` calls `start()` directly while `session.heldRenders` is undefined.
- Only `holdRendersForTests` sets it, called only by `frontmatter-schema.acceptance.ts` (and `holdRenders` by
  the simulated walks). The stress host runs neither.

## Smallest fix (test only, `test/integration/findInPreview.test.ts`)

1. In `waitFor`, poll again when the frame went away:

       try {
         if (await predicate()) return;
       } catch (error) {
         // The webview may replace its frame while a state is read: read again.
         if (!/Frame was detached|no visible Studio webview frame/u.test(String(error))) throw error;
       }

2. In `focusPageWithoutEdit` and `findFromBlockEditor`, read the edit mode inside `settle` through a fresh
   `liveFrame(page)`, and click the toggle and the title through a fresh `liveFrame(page)` too, instead of `live`.

The timeout keeps a real failure red: a frame that never stays ends as "Timed out waiting for ...".
