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

- A new block rule of the Markdown parser ends the HTML block of a tag line after that line when a card, grid or tab set, or a colon container a blank line would cut, follows. The source text is not changed, so shown code and source line numbers stay as written.
- A closing tag whose opening tag stands alone on a line of a paragraph above it, in the same container, is removed. Any other unpaired closing tag stays visible as text.
- Tests for both cases and for code that shows these tags; the requirement for context tags is updated.

## Impacts

Panels, cards and alerts written between context tags are drawn, and no text of the document is hidden. A context tag with no closing tag above a card stays literal text, and the card below it is now drawn.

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
