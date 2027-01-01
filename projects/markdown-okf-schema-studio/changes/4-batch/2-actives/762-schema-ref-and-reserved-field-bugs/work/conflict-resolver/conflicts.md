# CR-762 rebase onto 41a11a3 (CR-760)
Result: done, one commit, 4014151 -> 2aaaba2a1 (amended), not pushed.
Fast gate: the rules name none. Targeted checks asked by the steering session, after `just dev` (exit 0):
`npm run compile` pass; `node scripts/node-test.mjs unit "out/test/core/frontmatter/**/*.test.js"` 297/297 pass;
`just requirements-lint` pass (2 title-length warnings, EDIT-139 and EDIT-140).
Not run: `just check`; the gate log of 4014151 is stale.
open: none

## CHANGELOG.md, `## Unreleased`
Both sides added lines at the same place. Kept all, unchanged: the base's two `chore:` lines (CR-759, CR-758), then the branch's two `fix:` lines (CR-762).

## requirements/tiers/log.md (no conflict, `merge=union`)
Both 2027-01-01 entries (CR-761, CR-762) are complete. `scripts/requirements_log.py` added the missing blank line between them; amended into the branch's commit on the steering session's instruction (the card says no commit).

## Note
A bare `node --test` on the same files fails 9 tests (`markdown-it/lib/common/utils.js` not found); they pass through `scripts/node-test.mjs`, the project's runner.
