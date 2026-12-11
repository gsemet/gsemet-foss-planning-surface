## Summary

A web application can show and edit one Markdown file with the Studio, text in and changes out, without VS Code. This part adds the session-side foundation: three modes (`readonly`, `limited`, `readwrite`) enforced by the session, and the protocol messages a browser host needs. The browser host and `createStudio` follow in later commits of this pull request.

## Deliverables

- A mode edit policy on the preview session, set by the host. The VS Code host always sets `readwrite`, so the extension behaves as today.
- One table in the page-message gate classifying every page-to-host message as no write, reading-mode write or edit-mode message; a unit test fails on any unclassified type.
- New protocol messages with validators (mode change, notices, confirmations, file picker, key hand-back, asset failure).
- The Edit button is absent in `limited` and `readonly`; the stored edit mode is neither read nor written there.
- A `src/host-web/` layer boundary in the dependency rules, with no exception entry.

## Blast radius

Grade: 2. Shared session and protocol code changes; the VS Code host sets `readwrite` and its page carries no new control. Revert is possible but the protocol additions need checking.

## Known gaps

- **UNVERIFIED:** the browser host, `createStudio`, the bundle and the Chromium tests are not yet in this pull request.

<details>
<summary>Details</summary>

## Changes

Mode policy and gate in `src/session/`, new messages in `src/core/protocol/`, page-side handling in `src/page/`, layer rules in `.dependency-cruiser.cjs` and `CONTRIBUTING.md`.

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Local gates: `just check` (coder report)
- [ ] Review: approved at
- [ ] Verified at
- [ ] CI green at

</details>

## Internal references

CR-596, part 3 of 4 of the embeddable Studio stack.
