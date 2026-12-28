# CR-136 round 3: changelog entry

Result: done. CHANGELOG.md has the entry generated from 654f7bf; not committed.
Gate: none run (order: no preflight). `UV_PYTHON=3.12 just changelog`: exit 0.
open: none

## Checklist

- done: ran `UV_PYTHON=3.12 just changelog` in the worktree.
- done: `git diff` shows one added line under `### Feat`, `- **okfreq**: say what move and purge did not see or rewrite`; `git status` lists only CHANGELOG.md.
- done: no hand edit, no preflight, no commit.

## Line endings

The working copy of CHANGELOG.md is now CRLF (`ls-files --eol`: `i/lf w/crlf`, attribute `eol=lf`).
Git warns it will turn it back into LF, so the diff and a commit carry only the added line.
