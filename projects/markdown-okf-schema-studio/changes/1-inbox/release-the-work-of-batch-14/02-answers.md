# Answers

## Request of the user (2026-12-12)

- Prepare a release CR on top of the batch-14 stack, green, so the owner finds the stack and the release pull request ready in the morning; no interruption before it is there. The full request is in `intake/request.md`.

## Settled by the Chief of Staff (2026-12-12)

- The release version: not asked. The Release driver picks it from the kind of the changes and says why in the pull request body (the chantier rule for a release; the project's "version agreed with the owner" is met by the owner's review and merge of the version pull request).
- Scope: everything merged and queued in batch-14, including the CRs added after this one, which it waits for.
- Procedure: the project's own, `.agents/guidelines/release-process.guidelines.md`, the way "The version PR on top of a stack". Release notes in `docs/releases-notes/`, the highlights the owner's earlier notes asked for (a performance fix gets a highlight with figures).
- Grant: none. The tag and the publications wait for the owner; the release driver asks for no approval before the version pull request is ready.
- The long check: the heavy run dispatched on the top branch must be green before the version pull request is marked ready; a red heavy run is fixed (fix CRs) or reported, never skipped.
