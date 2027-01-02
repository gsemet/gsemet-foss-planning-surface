## Summary

A property value refused by the schema (99 where the maximum is 10) was written to the file when you pressed Ctrl+S after the refusal, although Enter had just refused it. Saving now keeps the refused value out of the file.

## Deliverables

What Ctrl+S does after a refused value:

| | File | Property field |
|---|---|---|
| Before | gets `count: 99` | closes |
| After | keeps `count: 2` | stays open with its message |

```mermaid
sequenceDiagram
    participant U as Writer
    participant P as Preview page
    participant H as Extension
    U->>P: type 99, Enter
    P->>H: save this value
    H-->>P: refused: must be <= 10
    U->>P: Ctrl+S
    P->>H: save the document (the refused value is not sent)
```

## Changes

- Save key (`src/page/features/blockEditor.ts`): a field holding refused text is not sent, at once and after a save still waiting for its answer. The rest of the document is saved.
- "Enter a valid number." now counts as a refusal too (`src/page/features/frontmatterValueEditor.ts`).
- One existing test expected the refused value to be written again on save. It now expects only the save request.

## Impacts

- The embeddable Studio's `dispose()` goes through the same save, so it no longer writes a refused value either.
- Known gaps:
  - Leaving the field another way (link, tab switch, hidden page, mode change) still writes the refused value, as before. Ctrl+S then a tab switch writes 99.
  - A value that was never checked (typed, then Ctrl+S without Enter) is still written.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [ ] New or changed tests (they fail on the previous code)
- [ ] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates:
- [ ] Review
- [ ] CI green

🤖 Generated with [Claude Code](https://claude.com/claude-code)
