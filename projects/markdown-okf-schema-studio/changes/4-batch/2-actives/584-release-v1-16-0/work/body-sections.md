## Summary

Publishes version 1.16.0: linked source and Studio panes, a review skill for agents, smaller Mermaid diagrams, faster very deep documents, and tighter file and URL checks. Merging this version commit tags and publishes the release.

## Deliverables

The version bump to 1.16.0, the changelog heading, and the release notes and announcement thread in `docs/releases-notes/2026-12-10-v1.16.0/`, shown below.

## Changes

- Version 1.16.0 in the npm manifest, lock file, plugin manifests and catalog.
- The unreleased changelog lines moved under `## 1.16.0`.
- Release notes and announcement thread.

## Impacts

See the release notes. No change of its own.

**Pictures to add before the merge:** two screenshots are prepared and not uploaded yet, so the notes and the thread have none: `split-source-and-studio.png` (the Markdown text beside Studio) and `mermaid-before-after.png` (the same diagram before and after). Adding them changes the head, so the long CI runs again.

No picture for the review skill (a chat exchange) or the speed of deep documents (a timing).

**Check before merging:**

- The changelog line about 20,000 nested levels compares two unreleased states. Version 1.15.1 ran out of memory on that document. The release notes use figures measured against 1.15.1.
- Content nested more than 256 levels deep is now cut with a message. The release notes say so under "Changed"; the changelog does not.

## Blast radius

Grade: 3. A release is published to both registries and cannot be unpublished by a revert.

## Test plan

- [ ] New or changed tests: none
- [x] Requirements: no behaviour change
- [x] Changelog: lines moved under `## 1.16.0`
- [x] Local gates: `just check` passed; `just preflight` (static and security stages on Windows) passed on the same sources with the pictures
- [ ] Review
- [x] CI green on 7dd3450, including the heavy run (integration, acceptance, perf, both stress legs)
