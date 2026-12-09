## Summary

A writer reviewing a Markdown document with a coding agent has no loop: the agent does not know when the writer has added a comment. This adds a second agent skill, `review`, that watches the Markdown files the agent edited or was pointed to, wakes about 10 s after the last change, reads what changed, and answers the writer's comments, either in the agent chat (default) or as a reply inside the file's Studio comment thread (`inline`).

## Deliverables

```mermaid
sequenceDiagram
    participant W as Writer (Studio preview)
    participant F as Markdown file
    participant S as watch.py
    participant A as Agent
    W->>F: adds a comment (saves)
    A->>S: uv run watch.py FILE
    S-->>A: exit 0 + diff (after 10 s of quiet)
    A->>A: judges: comment, remark or plain edit
    A->>F: comment.py reply (inline) or answers in chat
    A->>S: waits again (state kept between waits)
```

- `/markdown-okf-schema-studio:review [inline] [file ...]` (new skill `skills/review/`).
- `scripts/watch.py`: polling watcher, no dependency, state kept between waits, exit 0 (diff), 2 (unreadable file), 3 (timeout).
- `scripts/comment.py list|reply`: reads threads and appends a reply in the exact format Studio reads; never creates, resolves or deletes a thread.

## Changes

- New `skills/review/` (`SKILL.md`, `scripts/watch.py`, `scripts/comment.py`), self-contained and run with `uv` (PEP 723) or Python 3.11.
- Plugin manifests and README name both skills; the Codex manifest gains the `Interactive` capability.
- Tests: `test/build/test_review_skill.py` (shape, watcher, state, reply, list), `test/core/comments/reviewSkillReply.test.ts` (the reply is read back by `readThreadSource`, LF and CRLF), and a check that the review skill exists exactly once.
- Requirements: one StRS and three SwRS in review annotations; the plugin-manifest SwRS covers both skills.

## Impacts

No change to the extension. Agents that load the plugin gain a second skill. No visual change in the extension; the reply the agent writes shows in the Studio preview's open thread.

## Blast radius

Grade: 1. Additive content and tests; the manifests change only their description text. A plain `git revert` removes it.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Requirements: SwRS updated or added, markers in code and tests, `just requirements-update`
- [x] Changelog: one user-facing line under `## Unreleased` in `CHANGELOG.md`
- [x] Local gates: `just check` (15 steps) pass at 29292c7 (carried to b84d5f4: the rebase changed only the changelog line)
- [x] Review: inspector approved at 29292c7 (carried to b84d5f4)
- [x] CI green at b84d5f4 (11 checks pass, heavy jobs skipped)

## Known gaps

- The agent's own edits and replies show up in the next watcher report, so each reaction costs one extra wake (the agent recognises them and waits again).
- Not run in a live agent session with a Studio window: the scripts were proved on a scratch document and by a test that Studio reads the reply, not by a screenshot of the reply in an open thread.
- No long local gate was run; the CI checks at the head (static, security, visual and the others that run on a pull request) are green.
