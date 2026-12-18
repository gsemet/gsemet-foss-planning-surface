# Image-frame comments save in the web host with real image addresses

## Goal

In the embedded Studio (embed package, `readwrite` and `limited` modes) and in the Copilot App
canvas, a reviewer draws a frame on an image, types a text and clicks Save: the comment is saved,
like a text or a code comment in the same file. Today every Save, and every retry, answers "The
document changed meanwhile. Try again." Changing the frames of an existing image comment
(retarget) fails the same way and is fixed too. The fix ships in release 1.18.0.

## Cause (from the intake's diagnosis, reproduced on the real web host)

- The web panel replaces each placeholder image address `https://studio-embed.invalid/a/<path>`
  (`assetUrlOf`, `src/host-web/webPanel.ts`) with the address the application's `files.url` gives
  (`resolve`, which records it in the `addresses` map: address -> file path). The page's `<img src>`
  therefore holds the application's address.
- When the page sends `previewCommentCreate` with an `ImageTargetRequest`, or
  `previewCommentRetarget` with an `ImageRetarget` (`src/core/comments/imageTarget.ts`), its
  `target.src` is that application address. `onFrame` in `src/host-web/webPanel.ts` forwards the
  payload unchanged (`received.fire(payload)`).
- The session knows only the placeholder addresses: `webview.resources` is keyed by
  `assets.resourceUri(path)` plus the reference suffix (`src/session/webview.ts`, `resolveResource`).
  So `shows()` / `isRequested()` in `src/session/features/imageComments.ts` are false, and
  `planImageThread` (REVIEW-069) and `planImageRetarget` (REVIEW-075) return `DOCUMENT_CHANGED`.
- Not the cause, and unchanged: the document revision, the host's periodic `setText`, the
  `files.read -> ""` workaround.

## What changes

### `src/host-web/webPanel.ts` (the only source file changed)

- In `onFrame`, before `received.fire(payload)`, a message of type `previewCommentCreate` or
  `previewCommentRetarget` whose `target` has `kind: "image"` and a string `src` gets that `src`
  mapped back to the placeholder address of its file:
  - the longest address of the `addresses` map that is a prefix of `src` is found, with the same
    longest-prefix lookup `retry()` uses (factor it into one helper used by both, so they cannot
    drift);
  - `src` becomes `assetUrlOf(path)` followed by the rest of `src` after that address (the suffix:
    `#theme` fragment, query), so the session's `resources` key matches;
  - a `src` no address of the map prefixes (a `data:` picture, an inline SVG target with no `src`,
    an unknown address) is forwarded unchanged; the session then decides as today.
- Every address the panel ever gave is in `addresses`, the fresh ones of `retry()` included, so a
  picture whose first address failed and was asked again maps back too.
- The payload forwarded is a copy with the mapped `target`; the frame's object is not mutated.
- Nothing else in the message changes; no other message type is touched.

### Not changed

- The session (`src/session/`), `imageComments.ts`, the page (`src/page/`), the protocol and its
  validators, the VS Code host, the revision checks.
- VS Code: its page shows the `resourceUri` addresses the session keys by, so it is not affected.

### Requirements (`requirements/`)

- The restored behaviours are REVIEW-069 (create) and REVIEW-075 (retarget) in the web host. Where
  the web host's part is written is open question 1. Whatever the answer, the new test carries the
  matching `@tests_req` marker, `src/host-web/webPanel.ts` keeps its `@implements_req
  SwRS-MDOKFSTUDIO-EMBED-001` (and gains the new id if one is made), and the SwRS's
  `implemented_in_files` / `tested_in_files` list the files.
- `just requirements-update`, and a dated entry in `requirements/tiers/log.md` (2026-12-18 or the
  day of the change) saying which SwRS gained what.

### `CHANGELOG.md`

- One line under `## Unreleased`, for example: `- fix: in the embedded Studio and the Copilot canvas,
  a comment on a frame drawn on an image is saved, and its frames can be changed, when the
  application gives real image addresses; every Save answered "The document changed meanwhile"
  (CR-<n> fix-embed-image-frame-comment-address, PR #<n>)`.

### Release

- The CR goes into 1.18.0, in the stack below the release CR-640 (owner's word, 2026-12-18). The
  1.18.0 release notes are the release CR's work; this CR adds only the CHANGELOG line.

## Decisions (from `02-answers.md`)

- Fix location: the web host (`WebPanel`), not the session.
- Release: 1.18.0, in the stack below CR-640.
- Proof in the real Copilot App: the owner's, not the CR's.
- Rounds: the default.

## Out of scope

- The other-writer case (revision checks), which is correct.
- File change notification (inotify) for live collaboration.
- An image the application gives no address for (`data:,#<path>`, fails to load): it cannot be
  framed, as today.
- Any change to VS Code, the session or the page.

## Host and default matrix

| Host | Image address in the page | Before | After |
| --- | --- | --- | --- |
| VS Code | webview `resourceUri` (the session's key) | create and retarget save | unchanged |
| Web host, `files.url` gives an http(s) address | application address | "The document changed meanwhile" | create and retarget save |
| Web host, fresh address after a failure (`retry`) | second application address | refused | create and retarget save |
| Web host, themed picture (`#theme` suffix) or address with a query | application address + suffix | refused | saved, suffix kept |
| Web host, `data:` picture or inline SVG | as written / no `src` | saves | unchanged (forwarded as is) |
| Copilot App canvas | application address | refused | saves (owner's proof) |

## Evidence

1. Failing first. A test in `test/host-web/webStudio.test.ts`, through `startStudio` and `fakeApp`
   of `test/host-web/harness.ts` with `urls` set so `files.url` answers an `https://` address for a
   local image, in `readwrite` mode:
   - the page sends `previewCommentCreate` with an image target whose `src` is the application's
     address: the document gets the markers and the `<target>` with the address as the source writes
     it, and `onChange` is given that text; no "The document changed meanwhile" answer;
   - then `previewCommentRetarget` with new frames on that thread, `src` the application's address:
     the thread's `<target>` holds the new frames.
   Run on the base commit (`4d98eed4` or the CR's base), it fails with the `DOCUMENT_CHANGED`
   refusal; at the head it passes. The Driver records both runs.
2. A unit test in `test/host-web/webPanel.test.ts`: an image target's `src` reaches
   `onDidReceiveMessage` as the placeholder of its file; a `#theme` / query suffix is kept; a fresh
   address from `retry()` maps back; a `data:` or unknown `src`, and a target with no `src`, are
   forwarded unchanged; the frame's payload object is not mutated.
3. The existing `test/host-web/webPanel.test.ts` and `test/host-web/webStudio.test.ts` tests still
   pass (the intake's trial: 39/39).
4. `just requirements-lint`, `just requirements-update` (no diff left), `just check`, and
   `just preflight` (on Windows the static and security stages; CI runs the rest).
5. If the browser run is wanted, `test/host-web/studioInChromium.test.ts` or
   `hostBridgeInChromium.test.ts` may add the drag-and-save path in Chromium; not required (see open
   question 2).
6. The real Copilot App check is the owner's, after the PR is pushed: draw a frame, save, see the
   comment; change its frames, save.

## Open questions for the Chief of Staff

1. Requirements: the intake leaves the choice open. Extend SwRS-MDOKFSTUDIO-EMBED-001 ("The host
   asks the application for image addresses") with a scenario S5 "An image comment names the image
   by the file, not by the application's address" (create and retarget), or add a new EMBED SwRS
   (next free id, SwRS-MDOKFSTUDIO-EMBED-026) for it? Either way REVIEW-069 and REVIEW-075 are not
   rewritten.
2. Is a Chromium test of the real drag, frame and Save in the embedded page wanted in this CR, or are
   the two `test/host-web` node tests plus the owner's Copilot App proof enough?
