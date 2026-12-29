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

The same holds for a card without an alert or with blank lines, a grid, a tab set, a note around an alert, nested tags and a list item. In an included document, the text after the closing tag is outside the panel, but the card still shows as source.

For context tags directly after a line of text, the closing tag no longer shows; no panel is drawn there.

## Changes

- A blank line inside a card, grid, tab set or note no longer ends the block that an opening context tag starts. The parser confirms that the tag is a real one; a tag shown in code keeps its text and line numbers as written. The source text is not changed.
- Cards, grids and tab sets between context tags are now drawn. Before, the pass that draws cards ran before the context tags were read, so it never saw these.
- Where tags and containers do not nest, the document is read as before.
- A closing tag whose opening tag stands alone on a line of a paragraph above it, in the same container, is removed. Any other unpaired closing tag stays visible as text.
- Context tags are paired in time proportional to the text.
- Comments follow the page: text, code, pictures and diagrams in a card between context tags can be commented, and deleting a comment on such a card gives the source back as it did before.
- Tests for both cases, for code that shows these tags, for comments, for lines beside the card and for reading time; the requirement for context tags is updated.

## Impacts

Panels, cards and alerts written between context tags are drawn. An unclosed card between context tags is drawn, as it is with no tags.

## Known gaps

- A card between context tags in an included document still shows as source.
- The card can stay as source, as before this change, when HTML stands right above or around it with no blank line, when a tag pair crosses the fence of the card or opens in it right under text, when the card starts on the line of a list or quote marker and holds a blank line, or with more than 256 opening tags in one block.
- When an element, comment, code block or container is left open between the tags, or a card's text starts with a `---` that nothing closes, the page can differ from before: in rare cases a panel or some text is lost.
- A closing tag still shows as text when its opening tag continues the text of a list item or a quote that ends before it.
- Lines that show nothing in any card (option lines such as `:class-card:`, `%` comments, labels, link definitions and footnotes that nothing refers to) were visible while the card showed as source. They are now hidden, because the card is drawn.
- Some comments in such a card go around the whole pair of tags instead of the word, when the text touches the closing tag. Some list items in it still take no comment, as before.
- In a document that also holds `<picture>`, `<kbd>`, `<ins>`, `<del>` or `<mark>` alone on a line, comments on code, pictures and diagrams between context tags work as before this change.

## Blast radius

- **2**: shared rendering and comment-placement code; a plain `git revert` restores the previous behaviour.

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
