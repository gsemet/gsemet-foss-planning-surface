## Summary

Tools such as MarkSpec write HTML comments as technical markers (`<!-- markspec:begin -->`). The preview showed each one as a gray "comment" chip, which reads as review feedback, and turning `preview.showComments` off also hid the real feedback. You can now list comment prefixes to hide.

Fixes #828

## Deliverables

A new setting, `markdownOkfSchemaStudio.preview.hiddenComments`, default empty:

```json
"markdownOkfSchemaStudio.preview.hiddenComments": ["markspec:"]
```

A listed comment shows no chip and leaves no empty row. The entry is compared with the start of the trimmed comment, case-sensitive, with no wildcard. TODO chips, review threads and the Markdown source are not affected.

An application that embeds the Studio passes the same list, and can change it in place:

```ts
const studio = await createStudio(element, { ..., hiddenComments: ["markspec:"] });
studio.setHiddenComments([]); // replaces the list: every ordinary comment has its chip again
```

The list is part of the render, so it travels with every cache key:

```mermaid
flowchart LR
  S["VS Code setting"] --> R["render input"]
  E["createStudio / setHiddenComments"] --> R
  R --> M["comment markers pass"]
  R --> K["chunk cache, placement and shared render keys, comparison baseline"]
```

## Changes

- The renderer keeps a listed comment as a plain HTML node, as it already does for tool comments (`commentMarkers.ts`).
- Changing the list renders each open preview again, also when `settings.json` is the active editor, and waits for an open block editor to close.
- The side-by-side comparison cached the earlier text's page by path and text only; the list is now part of that key.
- Embedded Studio: the option and the method, `docs/embed/`, and the sample application.
- Requirements, user documentation and changelog.

## Impacts

With the default empty list, the page is the same as before. With a list, the listed chips disappear. The embedding API gains one option and one method; nothing is removed.

The same document in the VS Code preview, with `["markspec:"]` in the settings. Before (db8e520), the three markers show a chip:

![Before: three marker chips and one comment chip](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fa5fb5cb2d0dfb893293d30f781650e4c981807c/c17-before.png)

After (954f4ee), only the ordinary comment keeps its chip:

![After: only the ordinary comment chip](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/fa5fb5cb2d0dfb893293d30f781650e4c981807c/c17-after.png)

## Blast radius

Grade: 3, because the public embedding API grows and applications may start to depend on it. The setting and the rendering are local, and a `git revert` restores the previous behaviour.

## Autonomous decisions

- Spaces around an entry of the list are ignored, and an empty entry is dropped: `"note "` also hides `<!-- notebook -->`.
- The user-level requirement on showing comments as chips is left as it is.
- `setHiddenComments` given something that is not a list of strings ignores it and keeps the previous list, as `setTheme` does with an unknown theme.

## Human decisions

- A setting with user-chosen prefixes, rather than a fixed addition of MarkSpec markers to the built-in tool comments.
- Named `preview.hiddenComments`, read from user and workspace settings, not per folder.
- The embedded Studio gets the option and a method to change the list; the Copilot canvas gets no list in this change.

## Test plan

- [x] New or changed tests: renderer, session, web host and sample application tests for the list (they fail on the previous code, which has no list)
- [x] Requirements: SwRS updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` and `just ci-embed` passed at 954f4ee
- [x] Review: independent review approved, at 954f4ee (carried from f572294 over a rebase whose only conflict was in the changelog)
- [x] CI green at 954f4ee (the real VS Code jobs do not run on pull requests); behaviour checked at 954f4ee in Chromium and in a real VS Code window

🤖 Generated with [Claude Code](https://claude.com/claude-code)
