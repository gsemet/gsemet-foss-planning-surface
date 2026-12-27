# Host checks dropped file paths and user gestures itself

Defence in depth: two host handlers trust what the page sends. They matter only if a script already runs in the preview page; the review found no way for a document to get there.

Source: the performance and security review of 2026-12-25 (Griller session). The owner, 2026-12-27: filed in P1, not grilled yet. Every anchor below was read at the review and its code was still present on `main` `9bdf633c` (2026-12-27); the line numbers date from the review, so the grill rechecks them first.

## Dropped files can leave the workspace

- `previewDropFiles` decodes the path of a dropped `file:` address and accepts an encoded `..` (`src/core/mapping/dropReferences.ts`, `decodeURIComponent` near line 78; `src/session/features/sourceEdits.ts`).
- Input: the page posts `uris: ["file:///C:/ws/..%2F..%2FUsers/v/notes/secret.md"]`. `droppedFilePath` returns `C:\ws\..\..\Users\v\notes\secret.md` (the review ran this step). The host then reads the file and writes its first heading into the document as link text, which the page sees.
- Limits: needs script execution in the page, a trusted workspace, a `.md`, `.markdown` or `.mdx` name, and gives only the first heading within 64 KiB. That VS Code's workspace-folder check matches the unresolved path is from memory of its source, not tested.
- Proposed: resolve the path, then check real-path containment as `handlePasteImage` does.

## The page states its own user gesture

- `previewCopyText` and `previewExportHtml` carry `userGesture: true`, a flag the page supplies (`src/session/features/hostRequests.ts`, `src/session/features/htmlExport.ts`).
- `previewLink` opens a `mailto:` address or an https address of a trusted domain with no evidence of a click (`src/session/features/links.ts`).
- `previewBlocksPaste` makes the host read the user's clipboard and insert it into the document the page renders (`src/session/features/sourceEdits.ts`).
- Limits: needs script execution in the page. The scheme allowlist holds, and VS Code prompts for untrusted http(s) domains. Confirmed by reading.
- Proposed: require a gesture the host observed, or rate-limit and confirm the clipboard read and the non-http schemes.

## To decide at the grill

What the user sees when a request is refused, and whether the gesture part is worth its cost: a host cannot observe a click inside a webview, so "a gesture the host observed" needs a design.
