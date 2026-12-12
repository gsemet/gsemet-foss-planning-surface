# CR-601, round 2, follow-up (r2b)

## Item

- [done] CONTRIBUTING.md, forge hub passage: it now says the hub runs no git but the read of a
  listening project's `origin` URL, and the server none but its writer's, that read and that of a
  `cli.run` command, as AGENTS.md says it. The passage lists the hub's reads, so the issue read
  (`git remote get-url`, `gh api`, `issue-comment@1`) is added there too.

Only CONTRIBUTING.md changed. The rest of the round's uncommitted work is untouched.

## Gate

- `just check-changed origin/main`: pass (3416 passed, 38 skipped; release notes check ok).

## Open

- The same CONTRIBUTING.md passage still says a watcher stops "2 h after its start with no event
  for it that wakes", with no mention that AGENTS.md now applies the 2 h end only while the project
  does not listen to issues. Left as is: outside this item.
