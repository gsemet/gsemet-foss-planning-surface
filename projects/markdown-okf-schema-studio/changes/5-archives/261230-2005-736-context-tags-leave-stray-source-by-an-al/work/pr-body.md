## Summary

Context tags (`<context>` … `</context>`) written directly under a line of text left `</context>` as literal text in the preview. The opening tag is part of the paragraph and shows nothing, so the closing tag was read as alone.

## Deliverables

For this document:

```markdown
Some text.
<context>
> [!NOTE]
> Alerted.
</context>
```

| | The preview shows |
| --- | --- |
| Before | the text, the note, then a literal `</context>` |
| After | the text and the note |

The same holds with blank lines around the content, in a quote or a list item, with nested tags, around a card and in an included document. No panel is drawn there.

## Changes

- A closing context tag shows nothing when its opening tag, of the same name, stands alone on a line of a paragraph above it in the same container. Any other unpaired closing tag stays visible as text, and a later well-formed pair still makes its panel.
- Context tags are now paired in one reading of the blocks, so a document with many unclosed tags no longer slows down the preview.
- Tests for the hidden and the visible cases, comments, the depth limit and reading time; the requirement for context tags has a new scenario.

## Impacts

A closing context tag written under a paragraph no longer shows. No other text changes and no panel is added.

The preview in headless Chromium, light theme:

| Before (fe8faaf) | After (1c6a6a0) |
| --- | --- |
| ![Before: a literal closing tag under the note](https://github.com/user-attachments/assets/8d8771e3-4100-4642-bf85-95f8b84534ad) | ![After: the text and the note only](https://github.com/user-attachments/assets/40063170-75b0-418b-a8f2-6f0e3ab33442) |

## Known gaps

- A card, grid or tab set between context tags written with no blank lines can still show as source; with an alert inside it, the text after it can show in a code block. This change does not touch that case.
- A closing tag still shows as text when its opening tag continues the text of a list item or a quote that ends before it.
- A closing tag still shows as text when the line of its opening tag holds something else, or when the tag name holds `_` and the opening tag itself shows as text.
- The closing tag can no longer be selected for a comment. A comment made on it before stays in the file, highlights nothing and can still be deleted.
- A `(label)=` line just above a removed closing tag now names the block after it.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (the scenario and timing tests fail on the previous code; the depth test pins the existing limit)
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update` run before the rebase; `just requirements-lint` at 1c6a6a0 finds nothing for it to change
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed on the code of 1c6a6a0, run while the rebase had an unresolved `CHANGELOG.md` conflict
- [x] Review: approved before the rebase and the rebased change approved at 1c6a6a0 (only `CHANGELOG.md` conflicted)
- [x] CI green at 1c6a6a0 (jobs that run only on `main` or on request are skipped)

## Internal references

CR-736 context-tags-leave-no-stray-source-around-a-card-or-after-text, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

