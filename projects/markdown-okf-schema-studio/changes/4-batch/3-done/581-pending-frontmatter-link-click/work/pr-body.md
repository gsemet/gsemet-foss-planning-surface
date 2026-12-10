## Summary

In the properties table, a frontmatter link could stay in its loading state (text and spinner) and a
click on it did nothing; only a full preview refresh brought the links back. Now a pending link can be
clicked: it resolves on its own and, when its target is valid, is followed in the same click. The
loading state can no longer outlast the resolution: a failed resolution shows "Link unavailable", and a
Studio tab shown again after being hidden gets its resolved table back.

This pull request is stacked on #663 and merges after it.

## Deliverables

```mermaid
sequenceDiagram
    participant Page as Preview page
    participant Links as LinkController.resolve
    participant FM as FrontmatterController
    Page->>Links: click on pending link (okf-link:...)
    Links->>FM: analyzeLink(identity) - only that link
    FM-->>Links: one link result
    Links->>Links: document or revision changed? drop silently
    Links-->>Page: follow the target, or warn with the reason
```

A pending link is now a focusable link (`<a href="#" role="link" tabindex="0">`) that keeps its spinner
and carries the same navigation request as a resolved link.

## Changes

- `propertiesTable.ts`: a pending link renders as a link with the `okf-link:` navigation request,
  `data-okf-link-status="pending"` and `aria-busy`.
- `fileLinks.ts`, `okfFrontmatter.ts`, `frontmatter.ts`: `inspectFrontmatterLink` resolves one link
  with the same per-link function as the whole-table inspection; the click no longer analyses (or
  records) the whole table.
- `links.ts`: a result computed for a document, revision or preview that changed during the resolution
  is dropped silently.
- `frontmatter.ts`, `rendering.ts`, `pageLoadState.ts`: a failed link resolution turns each pending link
  into "Link unavailable"; a page reloaded after the panel was hidden receives the patched table again
  (the reloaded page used the first-paint HTML with pending links); a click on a pending link also
  schedules the enrichment.
- `propertiesStyles.ts`: a pending link keeps the colour of the surrounding text and shows a focus ring
  from the keyboard only; a Chromium test checks it in light and dark themes.
- A test-only hook holds back the link enrichment so a real-window test can click a pending link.

## Impacts

No visual change: the pending link keeps its look (the loading-links visual scenario renders
pixel-identical to the base). Links no longer stay stuck on loading, and a click on a loading link works.

## Autonomous decisions

- A click whose result is dropped because the document changed during the resolution stays silent.
- A failed resolution turns each pending link into "Link unavailable" with the message "The linked
  files could not be resolved: {error}".
- A click on the page still shown while the preview already switches to another document is followed
  as before.
- Both a move to another document and back, and a Studio tab hidden then shown, are tested.

## Blast radius

Grade: 2. The properties table rendering and the link click path are shared; a revert restores the
previous behaviour.

## Test plan

- [x] New or changed tests (those of the fixed behaviour fail on the previous code; the click and
      edit-mode page tests and the no-op guard tests pass on both)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` pass, `just preflight` pass at 6c926a7, visual capture frontmatter-schema 35 scenarios pass, two real-window integration scenarios pass
- [x] Review (approved at 6c926a7)
- [x] CI green, and the full real-window run green at 6c926a7 (run 48424529119, after one re-run of an unrelated comment-save test)

## Known gaps

- In the operating system's forced-colours mode, a loading link takes the system link colour.
- The Chromium look test is skipped in CI: it is not in the list of tests the visual job runs.

## Internal references

CR-581 (batch-13).
