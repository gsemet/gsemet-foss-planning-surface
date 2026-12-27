# Intent

## Why

The security review of 2026-12-25 found two places where the extension trusts what the preview page
sends. They matter only if a script already runs in the page, and the review found no way for a
document to get one there: this is defence in depth. The owner wants it in batch-16, before release
1.19.0.

## What

- A crafted drop message can no longer make the extension read a Markdown file outside the
  workspace. Dropping files of the workspace from the Explorer works as before.
- For the actions that should follow a click or a key press (copy, export, opening a link, pasting
  blocks), decide whether a stronger check is worth its cost: the extension cannot see a click made
  inside the page.
