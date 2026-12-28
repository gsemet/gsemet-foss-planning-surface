## Summary

What was copied or dragged from the preview carried the path of the document on the user's disk, account name included, in hidden attributes of the HTML. An exported page with a PlantUML file, or with a PlantUML diagram in an included document, carried the path of that file or document. Both are removed on the way out; the live page keeps them.

## Deliverables

| Way out | Before | After |
| --- | --- | --- |
| Raw copy, `text/html` | document and include paths, image address | none |
| Copy the browser used to do itself (no source text, old side of a side-by-side comparison, buttons and labels only, block selection) | the same | shown text and cleaned HTML |
| Drag of selected text, an image or a link | the same | cleaned HTML; no `text/uri-list` for an image |
| Drag of a link inside the project (heading, table of contents, another document, download) | the page's local address | no address, the link's shown text as plain text; web and mail links keep their address |
| HTML export | `data-plantuml-base` | removed |

A copied local image now pastes as its alternative text: its address only worked inside VS Code, and pasting it wrote the path into the document.

## Changes

- `src/page/features/rawCopy.ts`: the copied HTML loses every `data-*` attribute and, except on links, every resource address that is not `data:` or `#`; the page answers the `copy` cases it left to the browser and listens to `dragstart`.
- `src/core/export/exportContent.ts`: the export removes `data-plantuml-base`.
- Text fields, open editors and selections outside the content keep the browser's own copy. Drag handles are left alone.

## Impacts

No visual change: only what a copy, a drag or an export hands out differs, not what the preview shows. A page exported before this change must be exported again to drop the path. In the copied HTML, every link keeps its `href` as before.

## Blast radius

- **2**: copy and drag behaviour of the whole preview changes; a plain revert restores the previous one.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code; checked at `35a8f6a`, fix and tests unchanged at `c2cb9bb`)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `c2cb9bb`: `just check`: every step passed but `unit`, with one failure in `restrictedSettingsSession` (PlantUML settings, untouched here); that file alone passes
- [x] Review: approved at `c2cb9bb`
- [x] CI green at `c2cb9bb`
