# CR-744 stack rebase onto CR-748 (fd7928916)
Result: done, 1 commit, 5ef96afbfc2098dfdaef252120b7d95f2da2c0e7 -> b5d1943dbab206ab6ad260c102ef884fbe6c87be; not pushed, tree clean.
Command: `git rebase --onto fd7928916 fa2bc1ad7` (started by the stack driver), continued after the choices below.
Fast gate, as run on b5d1943db, all exit 0: `uv run --no-sync --group requirements python scripts/requirements_log.py --check requirements/tiers/log.md`;
`fnm exec -- npm.cmd run check:limits`; `just requirements-lint`; `fnm exec -- npm.cmd run compile`;
`fnm exec -- node scripts/node-test.mjs unit` on the CR's 5 test files (compiled): 42 pass, 0 fail.
`just check`: not run (order of the launching agent: low memory).
open: none

## CHANGELOG.md, "Unreleased" (conflict)
Kept both lines: CR-744 first, then upstream's CR-732 line.

## CONTRIBUTING.md, source patches paragraph (conflict)
CR-744 adds the tree depth patch of `myst-parser` to the list. Upstream (515fa1c00) removed the empty
contracts check. Kept CR-744's list with upstream's "unit and security tests".

## requirements/tiers/log.md (merged by git, no conflict)
Upstream's CR-748 entry and CR-744's entry lost the blank line between them: added it.

## Note
The commit's line counts in these three files are the same as before the rebase. Source and test files
merged without conflict.

## Earlier rebases
Onto fa2bc1ad7 (976f69fda -> aa1ac6ef4): no conflict, one log.md blank line. Onto cea3e07f6
(5968eef -> 976f69fda): CHANGELOG.md conflicted, both lines kept.
