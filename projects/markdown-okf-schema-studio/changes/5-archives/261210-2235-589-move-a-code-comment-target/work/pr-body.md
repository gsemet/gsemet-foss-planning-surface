## Summary

A review comment can point at an exact passage of a code block (the "target"), but that target was fixed for life: a reviewer could not say "this argument, not that one", and a passage that could no longer be found could only be recreated by deleting the thread and losing its discussion. The target can now be moved, resized or set again, and the code itself is never altered.

## Deliverables

With a thread's popover open, the reviewer drags a grip at either end of the highlight, or selects a passage in a code block and presses **Set target**. Either way only the thread's `<target>` element is written, as one undo step.

```mermaid
sequenceDiagram
    participant Reviewer
    participant Page as Preview page
    participant Host
    participant File as Markdown document
    Reviewer->>Page: drag a grip, or press Set target
    Page->>Host: previewCommentRetarget (thread id, block rank, start, end, text)
    Host->>File: write the new target into the thread block (one undo step)
    Host-->>Page: updated threads, or a refusal with its reason
```

| Where the thread's markers are | Grips | Set target |
| --- | --- | --- |
| Around the code block itself, with a passage that is still found | yes | yes |
| Around the code block itself, without a target, or with a passage no longer found | no (nothing to drag) | yes |
| Inside a list, admonition or quote, around the code, with or without a target | no | yes |
| Around a list, admonition, quote or other directive holding code, with a target | no | yes, in any of its code blocks |
| Around such a container, without a target | no | no |
| Inside a line of text | no | no |

## Changes

- A pure planner replaces or inserts the `<target>` element and keeps the rest of the document byte for byte, line endings included.
- One new page message, `previewCommentRetarget`, validated like the target of a new comment.
- The host refuses with "The document changed meanwhile. Try again." when the thread, the text or the block no longer match.
- What a thread may be offered is computed once, in core, and used by both the host and the page.
- Grips and "Set target" live in a new page module, `codeRetarget.ts`. The rendered HTML does not change.
- Requirements, user documentation and glossary updated.

Approved requirements changed (owner review requested): `StRS-MDOKFSTUDIO-REVIEW-003` now also covers moving a comment's target.

## Impacts

| | Before | After |
| --- | --- | --- |
| A grip at each end of the highlight (light) | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/4c8a7a08f656dd325a77193f7c5fe525d62bf2e0/grips-before-light.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/4c8a7a08f656dd325a77193f7c5fe525d62bf2e0/grips-after-light.png) |
| The same, dark theme | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/4c8a7a08f656dd325a77193f7c5fe525d62bf2e0/grips-before-dark.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/4c8a7a08f656dd325a77193f7c5fe525d62bf2e0/grips-after-dark.png) |
| A passage selected after opening a comment whose passage is no longer found: "Set target" joins "Comment" | ![before](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/4c8a7a08f656dd325a77193f7c5fe525d62bf2e0/set-target-before-light.png) | ![after](https://raw.githubusercontent.com/gsemet/markdown-okf-schema-studio/4c8a7a08f656dd325a77193f7c5fe525d62bf2e0/set-target-after-light.png) |

- Pointer only: there is no keyboard way to move a target.
- Moving a target does not change the file format. Version 1.16.0 shows a thread with a target as orphaned, including a thread that gains its first target through "Set target".

## Autonomous decisions

- While a grip is dragged, the popover stays open but is hidden, so that the code under it can be seen and reached by the pointer; it comes back on release.
- Code held in a quote, card, tab or figure behaves like code in a list or an admonition: "Set target", no grips.
- A thread with no target whose markers wrap such a container is offered neither.

## Known gaps

- When the target of an earlier thread covers all of the open thread's passage, the open thread shows only its badge while its grips stand in the code at the ends of its target.

## Blast radius

- **1**: local and isolated; a plain `git revert` restores the previous behaviour.
- **2**: several features or shared code; revert is possible but needs checks or follow-ups.
- **3**: wide impact (data, formats, CI, release, public API); rollback is complex or partial.

Grade: 2. It adds a write path into the reviewed document and touches the comment popover shared with prose comments; a revert is clean, and targets already moved stay valid.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passes (also part of `just preflight`); `just preflight` passes at 12537e6 on Windows, which runs the static and security stages only
- [x] Review: approved, committed as 12537e6
- [x] CI green at 12537e6, real VS Code jobs included

🤖 Generated with [Claude Code](https://claude.com/claude-code)
