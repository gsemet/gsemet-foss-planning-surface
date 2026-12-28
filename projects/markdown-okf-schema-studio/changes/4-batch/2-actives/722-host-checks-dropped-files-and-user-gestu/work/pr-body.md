## Summary

Dropping workspace files from the Explorer onto the preview writes a link to each, titled with the file's first heading. The extension checked the dropped address too late: a disguised path (an encoded `..`) or a workspace link leading outside could make it read a Markdown file outside the workspace.

This is defence in depth. Sending such an address needs a script already running in the preview page, and no way for a document to get one there was found.

## Deliverables

For a document in a workspace folder, a dropped file is now kept only when both its normalized path and its real path are inside a workspace folder.

```mermaid
flowchart LR
  U[dropped file: address] --> N[resolve . and ..<br/>refuse network paths]
  N --> F{path in a<br/>workspace folder?}
  F -- yes --> R{real path in a<br/>workspace folder?}
  R -- yes --> W[read the heading from the real path<br/>write the link to the dropped path]
  F -- no --> X[skipped]
  R -- no --> X
```

Without the fix, a drop of such an address in a real VS Code window writes a link to the outside file, titled with its heading. The address used here leaves the workspace by an encoded `..`.

Before (954f4ee): the outside file is linked, with its heading "Outside heading".

![Before: the source holds a link to the outside file](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7801c5304c27bb2111332f0f97867041250d91f5/before-outside.png)

After (d8d5c68): the drop writes nothing.

![After: the source is unchanged](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/7801c5304c27bb2111332f0f97867041250d91f5/after-outside.png)

## Changes

- `droppedFilePath` returns a normalized path and refuses a path that starts with two slashes or backslashes.
- The drop handler also checks the real path (links resolved) against the real paths of the workspace folders, and reads the heading from it. Any workspace folder counts.
- A standalone document keeps its rule: any local file, none read.
- The shared "is this path inside that folder" check no longer takes a name starting with two dots (`..drafts`) for a way out; only a `..` segment leaves the folder.

## Impacts

A writer who drops workspace files sees no difference. One visible change: a file reached through a workspace link that leads outside was accepted before and is now refused, as image paste and link following already do. When no dropped file is left, nothing is written and the existing notice "Only files inside a workspace folder can be dropped." is sent. Like the other drop refusals, it reaches screen readers only.

Also fixed, already present before this change: at the top of a workspace folder, a document under a folder such as `..drafts` showed no preview and refused a pasted image.

No visual change otherwise: no layout or style is touched.

## Known gaps

- Other checks of the same kind still take a name starting with two dots for outside, among them the one for images shown in the preview and the one for followed links.
- The refusal notice is not visible on screen, as before this change.

## Blast radius

The drop handler, the decoding of dropped addresses, and the inside-a-folder check that the preview, image paste, the image picker and restored panels share; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests: those of the fix fail on the previous code; the embedded Studio one passes on both, to show its drops still work. The real-window test of the drop runs in the on-demand CI jobs.
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: user-facing lines under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at d8d5c685
- [x] Review: approved, committed as d8d5c685
- [x] CI green: the pull request checks pass at d8d5c68, and so do the on-demand real-window integration jobs. In that on-demand run, one acceptance test (a wide table) times out, as it does on `main` at db8e520.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
