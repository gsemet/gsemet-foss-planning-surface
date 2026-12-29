## Summary

Context tags (`<context>` … `</context>`) around a card left the source in the preview: a literal opening tag, an unresolved directive, a warning, and a code block that swallowed the closing tag and the rest of the document. Context tags written directly after a line of text showed `</context>` as literal text.

## Deliverables

For this document:

```markdown
<context>
:::{card} Title
> [!NOTE]
> Alerted.
:::
</context>

After.
```

| | The preview shows |
| --- | --- |
| Before | a literal `<context>`, the card as source with a warning, `</context>` and `After.` inside a code block |
| After | the `context` panel, holding the card, holding the note; `After.` below the panel |

The same holds for a card without an alert or with blank lines, a grid, a tab set, a note around an alert, nested tags, a list item and an included document.

For context tags directly after a line of text, the closing tag no longer shows; no panel is drawn there.

## Changes

- Before parsing, a balanced pair of context tags that holds a card, grid or tab set, or a colon container with a blank line, has its tag lines separated by blank lines; source line numbers are kept.
- A closing tag whose opening tag stands alone on a line of a paragraph above it is removed. Any other unpaired closing tag stays visible as text.
- Tests for both cases and two new scenarios in the requirement for context tags.

## Impacts

Panels, cards and alerts written between context tags are drawn, and no text of the document is hidden.

## Blast radius

- **2**: shared rendering code; a plain `git revert` restores the previous behaviour.

Grade: 2

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

## Internal references

CR-736 context-tags-leave-no-stray-source-around-a-card-or-after-text, batch-16.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
