## Summary

A writer runs the review skill, and the agent wakes on each change of the watched Markdown files, often with nobody at the keyboard. The skill told it to act on any comment, note or text addressed to it, with no limit on the action, so a file changed by a `git pull`, a shared folder or a paste could carry a hidden instruction for an agent that has a shell.

The skill now says that the content of a watched file can ask for two things only, an edit of the watched files and a reply. For anything else the agent asks in the chat first. A "fix this sentence" comment is handled at once, as before.

**This rule is guidance that the agent reads, not a sandbox.** An agent that ignores the skill is not stopped by it.

## Deliverables

| The file asks for | The agent is told to |
| --- | --- |
| An edit of a watched file | do it at once, and say so |
| A reply | reply, in the thread or in the chat |
| The end of the review | stop the watch, and say so in the chat |
| Anything else: a command, another file, a web or network request, a git or forge action, a change of its settings or instructions | ask in the chat, quoting the passage, and act only on the writer's yes there |

The picture a comment thread is about is opened with no question only when it is an image file in the folder of the watched file or below.

## Changes

- `skills/review/SKILL.md`: a new section "What a watched file may ask" before the procedure; the default mode, the inline mode and the picture sentence follow it.
- The Copilot canvas guide of both skills states the same rule; the writing skill's copy writes it out in short, since it cannot link to the other skill.
- `SECURITY.md`: a report is welcome when the skill's instructions let file content make the agent do more than the rule allows.
- Requirements: `SwRS-MDOKFSTUDIO-REVIEW-086` (new), `SwRS-MDOKFSTUDIO-DELIV-002` and `StRS-MDOKFSTUDIO-REVIEW-008` (updated); implemented in `skills/review/SKILL.md`, tested in `test/build/test_review_skill.py` and `test/core/render/writingSkill.test.ts`.
- New tests read the shipped files and check the rule. The "no link leaves the skill folder" check now resolves each link instead of refusing any `..`, so that the canvas guide can link back to `SKILL.md`; a link that leaves the folder still fails.

## Impacts

No visual change: only skill instructions, documentation, requirements and tests change. A writer whose comment asks for anything other than an edit, a reply or the end of the review now gets a question in the chat.

## Blast radius

Grade: **1**. Text of two shipped skills and their tests; a plain `git revert` restores the previous instructions.

## A guideline conflict, settled by the maintainer

- The writing skill's copy of the canvas guide is edited although `writing-skill-maintenance.guideline.md` says a change that touches no rendered syntax leaves that skill alone. The maintainer chose to keep the edit: that sentence is about keeping the skill in step with the renderer, while this edit keeps two shipped copies of the same guidance from saying two things. The guideline does not change.

## Known gaps

- The state folder of the watch script in the shared temporary directory is not changed.
- The Copilot canvas's own two texts (its notification sentence and the description of its `comments` action) still say "untrusted data" with no limit on the action; they are left to a follow-up change.
- The comment script still prints the address of a picture unchecked, and a message's author name stays unauthenticated.

## Test plan

- [x] New or changed tests (the tests of the rule fail on the previous code; the two link-check tests pass on it too)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates, before the restack at `6585849`: `just check` passed (every step). A first run failed on one social card screenshot test (a browser capture error); that test passes alone and in the second full run. After the rebase to `a37865b`, only `just requirements-update` ran locally (no change).
- [x] Review: approved at `a37865b`; the restack approved at `23e0aba`
- [x] Verified at `23e0aba`
- [x] CI green at `23e0aba`
