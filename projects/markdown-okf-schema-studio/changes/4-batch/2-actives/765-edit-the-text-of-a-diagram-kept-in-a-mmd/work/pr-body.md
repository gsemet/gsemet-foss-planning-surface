## Summary

A reader can double-click a box or a labelled arrow of a Mermaid diagram written in a document and rewrite its text. On a diagram kept in a `.mmd` file nothing opened: the reader had to open the file and find the label. This change gives `.mmd` diagrams the same edit in VS Code.

## Deliverables

Double-click, type, Enter: the label is written in the `.mmd` file, which is saved at once.

```mermaid
sequenceDiagram
  participant Preview
  participant Host
  participant Mmd as .mmd file
  participant Doc as Markdown document
  Preview->>Host: lines, target, new text
  Host->>Mmd: read under the include rules, check it still holds the drawn text
  Host->>Mmd: rewrite the label and save
  Host->>Doc: update the comment threads on the element
```

## Changes

- The preview offers the field on the three forms that draw a `.mmd` file: a `{mermaid}` directive with a path, an image link alone on its line, and a `{figure}` or `{image}` directive.
- The host finds the file from the document, reads it under the include rules and refuses a file with unsaved changes.
- Only the label changes: line endings, byte order mark, frontmatter, directives and comments are kept.
- Comment threads on the element are updated in the Markdown document, as a separate undo step of that document.
- Fix found on the way: a `.mmd` file starting with a byte order mark above a frontmatter gave no element, so it could not be commented either.

## Impacts

VS Code only: the embedded web Studio and the Copilot canvas show no field. With comments hidden or turned off, a click opens the file as before.

## Blast radius

Grade: **2**. The edit writes a second file of the workspace, and the change touches the shared reader of diagram elements. A `git revert` restores the previous behaviour.

## Known gaps

- Saving applies the user's VS Code save settings (for example trimming trailing spaces), which can change other bytes of the `.mmd` file.

## Test plan

- [x] New or changed tests (the tests of the new behaviour fail on the previous code where checked; the cases expecting no field would pass there by nature)
- [x] Requirements: SwRS added and updated, markers in code and tests, `just requirements-update`
- [x] Changelog: one `feat:` and one `fix:` line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` on the rebased head: every step passed but the release tests, where a pinned list of test files lacked the new one; fixed, and that test file rerun passes. The full `just check` was not run again
- [x] Review
- [ ] CI green
- [ ] Real VS Code scenario (heavy CI jobs, not run locally)

🤖 Generated with [Claude Code](https://claude.com/claude-code)
