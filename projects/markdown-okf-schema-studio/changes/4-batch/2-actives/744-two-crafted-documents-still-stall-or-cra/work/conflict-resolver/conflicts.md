# CR-744 rebase onto origin/main (fa2bc1ad7)
Result: done, no conflict, 976f69fda -> aa1ac6ef4181807f07ac142a4b0718b6a1933198; not pushed.
NOT CLEAN: `requirements/tiers/log.md` has one blank line STAGED, not committed. Amend it in (`commit --amend --no-edit`) before the push.
Fast gate, as run: `just requirements-lint` on aa1ac6ef4 alone: exit 1, "requirements-log: line 13: a heading needs exactly one blank line before it".
With the staged line: `just requirements-lint` exit 0; `fnm exec -- npm.cmd run compile` exit 0.
`just check` and tests: not run (order of the launching agent: low memory, CI is the gate).
open: none

## requirements/tiers/log.md (merged by git, no conflict)
Upstream's "Faster first preview" entry and CR-744's entry, both under 2026-12-29, lost the blank line between them.
Choice: add that one line. Both entries are otherwise whole.

## CHANGELOG.md (merged by git, no conflict)
Both sides' "Unreleased" lines kept.

## Overlap with upstream (cea3e07f6..fa2bc1ad7)
Files changed by both: `CHANGELOG.md` and `requirements/tiers/log.md` only. No source, test or SwRS file.
No source file was edited by this rebase. Upstream did change `src/core/render/mystRenderer.ts` and
`highlight.ts`, next to CR-744's render files; the compile passes, their tests together were not run.
`git range-diff` of the old and new commit differs only in the log.md context.

## Earlier rebase (onto cea3e07f6, 5968eef -> 976f69fda)
CHANGELOG.md "Unreleased" conflicted: kept both lines, CR-744 first. Its `just check` failed on
release-tests (a time limit, passed alone) and security (Verifier's leftover copies under `out/`);
output in `work/gates/conflict-resolver-check-976f69fda.txt`.
