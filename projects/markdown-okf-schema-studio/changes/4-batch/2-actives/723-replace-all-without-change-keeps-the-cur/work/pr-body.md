## Summary

In the find bar, a Replace all that leaves the text as it was (by the same text, or by `$&` with the regular expression option) kept the current match, while every other Replace all goes to the first one. The first match is now current in this case too.

## Deliverables

Three matches, the second one current, Replace all by the same text:

| | Count | Page |
| --- | --- | --- |
| Before | "2 of 3" | does not move |
| After | "1 of 3", the first match painted as current | does not move, no folded section opens |

A reader who moves (Enter, Shift+Enter, F3, the arrows) before the answer arrives keeps the match they moved to.

## Changes

- `src/page/modules/findBar.ts`: when the host answers that nothing changed, Replace all now sets the first match as current and updates only the highlight and the count, without scrolling or unfolding.

## Impacts

After such a Replace all, Enter goes to the second match, which can be far from where the reader was. The page itself does not move.

Replace all by the same text, from "2 of 3", before (68d0e10) and after (4a0406b), in the embedded Studio (the Studio packed for web applications) in a headless Chromium:

![Before 68d0e10: the count stays 2 of 3](https://github.com/user-attachments/assets/eb0bfe54-4cd8-45ee-b94e-43aea6b408de)

![After 4a0406b: 1 of 3, the first match highlighted](https://github.com/user-attachments/assets/52847909-5525-4199-a6cf-f68a237ac53d)

## Blast radius

One branch of the find bar, reached only when a replacement changes nothing; a plain `git revert` restores the previous behaviour.

Grade: 1

## Test plan

- [x] New or changed tests (they fail on the previous code, except the one that guards the reader's own move)
- [x] Requirements: SwRS updated, markers in tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` passed at 4a0406b
- [x] Review: approved at 2567b41 (working tree), committed and carried over a clean rebase to 4a0406b
- [x] CI green at 4a0406b

## Internal references

- CR-723 replace-all-without-change-keeps-the-cur (batch-16)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

