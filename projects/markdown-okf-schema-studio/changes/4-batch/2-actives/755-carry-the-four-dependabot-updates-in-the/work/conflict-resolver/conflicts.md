# CR-755 rebase conflicts
Result: rebased 2dd36a9c4..a87ede4 onto origin/main dc84f3805; 4 commits, head 8da72d76b, no merge commit, messages unchanged, worktree clean, not pushed.
Fast gate: full `just check` not run (caller's order, low memory). `fnm exec -- npm run compile`: pass; `fnm exec -- node scripts/node-test.mjs unit "out/test/core/frontmatter/**/*.test.js"`: 282 pass, 0 fail.
open: none

## CHANGELOG.md, Unreleased (commit 1/4)
Kept all lines of both sides. The two CR-755 lines go first, above main's CR-733 and CR-752 lines (newest on top).

## requirements/tiers/log.md (no conflict marker, fixed by hand in commit 1/4)
Git placed the CR-755 `## 2026-12-31` section below main's `## 2026-12-30`; moved it to the top (rebase `edit` stop, then `rebase --continue`).

## package.json, package-lock.json
No conflict. Against origin/main they differ only by the CR's dependency updates; `npm ls --package-lock-only --depth=0` exits 0 with no invalid or missing entry.
