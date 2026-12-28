## Summary

What was copied or dragged from the preview carried the path of the document on the user's disk, account name included, in hidden attributes of the HTML. An exported page with a PlantUML file carried the path of that file. Both are removed on the way out; the live page keeps them.

## Deliverables

| Way out | Before | After |
| --- | --- | --- |
| Raw copy, `text/html` | document and include paths, image address | none |
| Copy the browser used to do itself (no source text, old side of a card, chrome only, block selection) | the same | shown text and cleaned HTML |
| Drag of selected text, an image or a link | the same | cleaned HTML; no `text/uri-list` for an image |
| Drag of an in-page link (heading link, table of contents) | the page's local address | cleared; web links keep their address |
| HTML export | `data-plantuml-base` | removed |

A copied local image now pastes as its alternative text: its address only worked inside VS Code, and pasting it wrote the path into the document.

## Changes

- `src/page/features/rawCopy.ts`: the copied HTML loses every `data-*` attribute and, except on links, every resource address that is not `data:` or `#`; the page answers the `copy` cases it left to the browser and listens to `dragstart`.
- `src/core/export/exportContent.ts`: the export removes `data-plantuml-base`.
- Text fields, open editors and selections outside the content keep the browser's own copy. Drag handles are left alone.

## Impacts

No visual change. A page exported before this change must be exported again to drop the path. Links keep their address as before.

## Blast radius

- **2**: copy and drag behaviour of the whole preview changes; a plain revert restores the previous one.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates at `c2cb9bb`: `just check`: every step passed but `unit`, with one failure in `restrictedSettingsSession` (PlantUML settings, untouched here); that file alone passes
- [x] Review: approved at `c2cb9bb`
- [x] CI green at `c2cb9bb`
