## Summary

In the embedded Studio (`readwrite` and `limited` modes) and in the Copilot App canvas, drawing a frame on an image, typing a text and clicking Save always answered "The document changed meanwhile. Try again.", and so did changing the frames of an existing image comment. The web panel gives the page the application's own image addresses, while the session only knows the placeholder addresses it handed the panel, so it took every image comment for a stale one. The panel now maps an image target's address back to the placeholder of its file before the session sees it, and these comments save like text and code comments do.

## Deliverables

- An image comment created or retargeted in the web host is saved, including for a themed picture (`#theme`) or an address with a query, and for a fresh address given after a failed load.
- A `data:` picture, an unknown address or a target with no `src` is forwarded unchanged, as before.
- VS Code, the session and the page are untouched.

## Changes

- `src/host-web/webPanel.ts`: the longest-prefix lookup of `retry()` becomes one helper; `onFrame` uses it to rewrite the `src` of an image target of `previewCommentCreate` and `previewCommentRetarget` into the placeholder address plus the rest of the original `src`. The forwarded message is a copy; the frame's object is not mutated.
- New SwRS `SwRS-MDOKFSTUDIO-EMBED-026` with its markers, index entry, a link from `StRS-MDOKFSTUDIO-EMBED-001` and log entry; `CHANGELOG.md` line.

## Impacts

User-visible fix: image-frame comments save in the embedded Studio and the Copilot canvas. No visual change.

## Blast radius

Grade: **1**. One function of the web host's panel; `git revert` restores the previous behaviour.

## Known gaps

- **UNVERIFIED:** the real Copilot App canvas check (draw a frame, save, change its frames, save) is the owner's, after the push.
- `just requirements-lint` fails at the base too (okfreq `superseded_by` resolution in two GFM requirements), and the `unit` step of `just check` hangs locally on `cfmSpec.browser`; CI is the gate for both.

## Test plan

- [x] New or changed tests (they fail on the previous code): the new `webStudio` and `webPanel` tests failed on the base with "The document changed meanwhile" and an unmapped address.
- [x] Requirements: SwRS-MDOKFSTUDIO-EMBED-026, markers in code and tests
- [x] Changelog: one line under `## Unreleased`
- [x] Local gates at `93076651` (carried from `0c7d697`) (the later commit only fills the changelog PR number): type check, `webStudio` and `webPanel` tests 42/42.
- [x] Review: approved at `4d98eed` (committed as `0c7d697`, carried to `93076651`)
- [x] Verified at `bff19da` (carried from `77a1f1e`)
- [x] CI green at `bff19da`

## Internal references

CR-645 fix-embed-image-frame-comment-address, batch-15.
