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
- New `src/page/modules/codeSelection.ts` reads a passage selected in a code block;
  `commentCompose.ts` offers the button over it and `commentPlan.ts` highlights it.
- The review skill's `comment.py list` shows a thread's target.
- Requirements, user documentation, writing skill, glossary and changelog.

## Impacts

- Fenced and indented code and the `{code}`, `{code-block}`, `{sourcecode}` and `{code-cell}`
  directives take a comment on a passage. Diagrams, math, included content, raw HTML code and code inside a footnote
  definition do not.
- A passage over 10 000 characters offers no Comment button.
- An older version of the extension shows such a thread as orphaned and never rewrites it.

Before is `3701e61`, after is `622c5eb`.

| What changes | Before | After |
| --- | --- | --- |
| Selecting code: no Comment button before, one after (light) | ![before, comment-button, light](verifier/evidence/before-comment-button-light.png) | ![after, comment-button, light](verifier/evidence/after-comment-button-light.png) |
| Selecting code: no Comment button before, one after (dark) | ![before, comment-button, dark](verifier/evidence/before-comment-button-dark.png) | ![after, comment-button, dark](verifier/evidence/after-comment-button-dark.png) |
| The passage is highlighted; an older version lists the thread as orphaned (light) | ![before, highlight, light](verifier/evidence/before-highlight-light.png) | ![after, highlight, light](verifier/evidence/after-highlight-light.png) |
| The passage is highlighted; an older version lists the thread as orphaned (dark) | ![before, highlight, dark](verifier/evidence/before-highlight-dark.png) | ![after, highlight, dark](verifier/evidence/after-highlight-dark.png) |
| The thread opens from the highlighted code (light) | ![before, popover, light](verifier/evidence/before-popover-light.png) | ![after, popover, light](verifier/evidence/after-popover-light.png) |
| The thread opens from the highlighted code (dark) | ![before, popover, dark](verifier/evidence/before-popover-dark.png) | ![after, popover, dark](verifier/evidence/after-popover-dark.png) |
| The passage is gone: badge on the block and "Target not found" (light) | ![before, target-not-found, light](verifier/evidence/before-target-not-found-light.png) | ![after, target-not-found, light](verifier/evidence/after-target-not-found-light.png) |
| The passage is gone: badge on the block and "Target not found" (dark) | ![before, target-not-found, dark](verifier/evidence/before-target-not-found-dark.png) | ![after, target-not-found, dark](verifier/evidence/after-target-not-found-dark.png) |

On a light code background (after only), open and resolved:

![light code background, open](verifier/evidence/after-light-code-open.png)
![light code background, resolved](verifier/evidence/after-light-code-resolved.png)

**Approved requirements changed** (for the owner to review):
`StRS-MDOKFSTUDIO-REVIEW-003`. Before: "Selections in code, diagrams, math, the properties table
and open editors offer no comment." After: "Selections in diagrams, math, the properties table and
open editors offer no comment; a selection inside one code block comments on that exact passage, the
code left unchanged."

## Autonomous decisions

- A page element made of several source blocks (raw HTML or a `<details>` section holding Markdown,
  a `+++` section) counts their code blocks together. For those only, the host subtracts the code
  blocks standing before the thread's start marker from the sent rank, then still requires the
  passage at its positions. Every other mismatch is refused as before.
- In code, the highlight is an underline with a light tint, so that the code stays readable on both
  light and dark code backgrounds.

## Blast radius

The comment thread format written in documents gains an element; a revert leaves such threads shown
as orphaned, with their text intact.

Grade: 3

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated and added, markers in code and tests, `just requirements-update`.
      Added `SwRS-MDOKFSTUDIO-REVIEW-237` to `240`, changed `021`, `038`, `049`, `054`, `225` to
      `228`, `230` and `233`; code in `src/core/comments/`, `src/page/modules/` and
      `src/session/features/`, tests in `test/core/comments/`, `test/page/modules/` and
      `test/session/`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check`, `just requirements-lint`, `just requirements-ids-check` at `85cc9e4` (since then only a test, the changelog line and the
      secrets baseline changed; CI green at `622c5eb`);
      `just security-scan` at `622c5eb`
- [x] Review: approved at `9e20055` before the rebase, conflict resolution approved at `85cc9e4`,
      the last fix approved before its commit `622c5eb`
- [x] CI green: pull request checks and the full run with real VS Code at `622c5eb`

## Known gaps

- Code written as raw HTML takes no comment on a passage.
- Code inside a footnote definition takes no comment on a passage.

## Internal references

CR-588 code-comments
