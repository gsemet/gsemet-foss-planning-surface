# A keystroke moves the changed chunks, not the whole document

## Why
While the owner types in a large document, each keystroke changes one part of the page, but Studio still handles the whole document several times: the renderer returns the page HTML twice, the host searches all of it for images and links, and the host sends the whole source text to the page. The review that found this timed nothing.

## What
- First measure one keystroke in a large document, with each of these costs apart.
- Then make the changes the measure supports, so that the work follows what changed, not the size of the document.
- The page, the security checks and the copy as Markdown stay exactly as they are.

## When
In batch-16, before release 1.19.0 (owner, 2026-12-27).

## Source
`intake/request.md`. The item was not grilled.
