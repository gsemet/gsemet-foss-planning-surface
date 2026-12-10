<!-- title: feat: comment an exact passage inside a code block -->

## Summary

A review comment could not be started inside a code block: the reviewer could only comment on the
whole block, not on one argument of one line. A selection inside a code block now offers the Comment
button, and the preview highlights exactly that passage. The code in the document is never altered.

## Deliverables

The thread keeps its markers around the whole block and gains a `<target>` that names the passage:

```html
<!-- COMMENT:t_1a2b3c4d:thread
<target kind="code" block="1" start="2:12" end="2:25">
width * height
</target>
<comment id="c_5e6f7a8b" name="Ada" date="2026-12-10T13:00:00.000Z">
Should this round the result?
</comment>
-->
```

On every read, the passage is looked for in its own code block only:

```mermaid
flowchart TD
    A[At the stored position?] -->|yes| F[Highlight it]
    A -->|no| B[Elsewhere in the same block?]
    B -->|yes: the nearest occurrence| F
    B -->|no| N[Badge and popover: Target not found]
```

## Changes

- New `src/core/comments/codeTarget.ts` (the target and how it is found again) and `shownCode.ts`
  (which code blocks count).
- The thread format reads and writes `<target>`; the host checks that the sent text is still at the
  sent position before it writes.
- New `src/page/modules/codeSelection.ts`: the Comment button over code, and the highlight.
- The review skill's `comment.py list` shows a thread's target.
- Requirements, user documentation, writing skill, glossary and changelog.

## Impacts

- Fenced and indented code and the `{code}`, `{code-block}`, `{sourcecode}` and `{code-cell}`
  directives take a comment on a passage. Diagrams, math, included content and raw HTML code do not.
- A passage over 10 000 characters offers no Comment button.
- An older version of the extension shows such a thread as orphaned and never rewrites it.

**Approved requirements changed** (owner's review requested):
`StRS-MDOKFSTUDIO-REVIEW-003`. Before: "Selections in code, diagrams, math, the properties table
and open editors offer no comment." After: "Selections in diagrams, math, the properties table and
open editors offer no comment; a selection inside one code block comments on that exact passage, the
code left unchanged."

## Blast radius

The comment thread format written in documents gains an element; a revert leaves such threads shown
as orphaned, with their text intact.

Grade: 2

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated and added, markers in code and tests, `just requirements-update`
- [ ] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [ ] Local gates: `just check`, `just requirements-lint`
- [ ] Review
- [ ] CI green

## Known gaps

- Code written as raw HTML takes no comment on a passage.

## Internal references

CR-588 code-comments
