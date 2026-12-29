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

- A new block rule of the Markdown parser: when a card, grid or tab set, or a colon container a blank line would cut, stands between a pair of context tags, the lines between the two tags are read as a container of their own, as for a quote. The source text is not changed, so shown code and source line numbers stay as written.
- A guard: when that reading would lose a panel, or text on a line beside or just below the directive, the pair is read as before. The guard does not cover lines inside a card that is now drawn: they follow the rules of any card.
- A new comment can still be placed on text beside or inside a card between context tags: its thread block goes below the closing tag where it cannot stand between the two tags.
- Context tags are now paired in time proportional to the text.
- A closing tag whose opening tag stands alone on a line of a paragraph above it, in the same container, is removed. Any other unpaired closing tag stays visible as text.
- Tests for both cases, for code that shows these tags, for lines beside the card and for reading time; the requirement for context tags is updated.

## Impacts

Panels, cards and alerts written between context tags are drawn. An opening tag with no closing tag above a card stays as before.

## Known gaps

- Lines inside a card that show nothing in any card (option lines such as `:class-card:`, `%` comments, labels, link definitions and footnotes that nothing refers to) were visible while the card showed as source. They are now hidden, because the card is drawn.
- The card can stay as source, as before this change, when HTML stands right above or around it with no blank line, or when an element, comment, code block or directive is left open, or a tag line sits inside the directive, or an unknown element or a link definition stands between the tags.
- A comment written below the pair that showed as code only because the unclosed card swallowed it is now hidden, as any comment is.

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
