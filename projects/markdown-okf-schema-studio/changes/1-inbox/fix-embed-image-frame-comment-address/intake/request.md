# Image-frame comment cannot be saved in the embedded Studio

Owner's request (2026-12-18): fix now, in release 1.18.0.

Symptom: in the embedded Studio (embed 1.17.0, readwrite and limited) and in the Copilot App canvas, drawing a frame on an image, typing a text and clicking Save gives "The document changed meanwhile. Try again." on every retry. Text and code comments save fine in the same file.

Diagnosis (read-only agent, reproduced on the real web host, 2026-12-18):
- Cause: the page's `<img src>` holds the URL returned by the host's `files.url`. `WebPanel.onFrame` (`src/host-web/webPanel.ts` ~339) forwards `target.src` unchanged. The session only knows the placeholder address `https://studio-embed.invalid/a/<path>` (keyed by `assets.resourceUri`, `src/session/webview.ts` ~270), so `isRequested()` / `shows()` in `src/session/features/imageComments.ts:31-40` is false and `planImageThread` returns DOCUMENT_CHANGED (:100).
- Not the cause: the document revision, the host's periodic `setText`, the `files.read -> ""` workaround.
- VS Code is not affected. Retarget of an existing image frame (`planImageRetarget`, imageComments.ts:165) uses the same check and probably fails the same way (not run).
- Smallest fix tried and reverted: in `WebPanel`'s `onFrame`, before `received.fire(payload)`, map an image `target.src` back to its placeholder with the longest-prefix lookup in the `addresses` reverse map that `retry()` already uses, keeping the suffix (`#theme`, query). ~6 lines; webPanel and webStudio tests 39/39.
- Needs: a `test/host-web` test failing on current code; SwRS EMBED-001 ("host asks the application for image addresses") extended or a new EMBED SwRS (REVIEW-069 create and REVIEW-075 retarget are the behaviours restored); a CHANGELOG line.
- Other-writer case (revision checks) is correct; out of scope. File change notification (inotify) for live collaboration is a separate subject, out of scope.
