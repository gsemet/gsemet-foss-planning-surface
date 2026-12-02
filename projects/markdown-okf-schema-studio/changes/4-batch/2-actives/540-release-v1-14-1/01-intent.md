# Intent: Release v1.14.1

## What the owner asked (2026-12-02, verbatim)

"Corrige et fait une release .1"

Given after Open VSX refused the VSIX of v1.14.0.

## Why

v1.14.0 is out on the VS Code Marketplace, as a GitHub release and on the Pages, but not on Open
VSX: its secret scan refused the VSIX ("Potential secret found in
extension/out/bundle/excalidrawPreview.js:1 (rule: gcp-api-key)"), the public Firebase key of
excalidraw.com that the Excalidraw bundle carried. Open VSX users (VSCodium, Cursor) still get
1.13.0. CR-539 removes that key at bundling time and adds a check that scans the whole VSIX before
a tag. Users get that fix, and Open VSX users get everything of 1.14.0, only through a new version.

## Outcome

Version 1.14.1 published by the project's own release procedure, after CR-539 is merged and the CI
of `main` HEAD is green: a version pull request with notes that say plainly that 1.14.0 never
reached Open VSX and that 1.14.1 carries the fix; once merged, the tag, the GitHub release, the VS
Code Marketplace and Open VSX all serving 1.14.1, and the release report. The tag v1.14.0 stays as
it is. The announcement thread stays a draft the owner posts.
