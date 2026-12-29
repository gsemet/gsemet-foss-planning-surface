# CR-748 description pass, PR 904

Result: VERIFIED
Head: a740de45f8bacad2323d9a5cd0f18796a643fec5
open: none (two wording items below)
Judged: the body and title posted on the forge; `diff` with `work/pr-body.md`: only a trailing blank line.

## Checks, all at a740de4

D1 renders: `gh api .../pulls/904` (full+json, `body_html`): seven sections, code fence, table of eight rows, three decisions, six checked boxes, the closing line. No image, so no look. `headRefOid` = worktree `HEAD` = a740de45f8bacad2323d9a5cd0f18796a643fec5; draft, base `main`.

D2 matches the diff: `git diff HEAD^ HEAD` (26 files). The nine places named under Changes use `isWithin` (seven corrected, `isInsideFolder` and `isPathWithin`); eight new tests, one per table row; rows in seven SwRS files, `tiers/log.md` entry, one `CHANGELOG.md` line. The code sketch equals `src/core/path/isWithin.ts`. Nothing delivered is left out.

D3 stated facts: table and refusals "as before": C1 to C7 of `verify.md`, `verifier/evidence/before.txt` and `after.txt` (one exception of scope, first wording item). No `startsWith("..")` line: C9. Tests fail on the previous code: C1 to C7, `newtests-on-base.txt`, `watch-test-base.txt`. "Only widens": old and new expressions in the diff differ only for a relative path that starts with `..` and is not `..` or `../`.

D4 checked boxes:
- `just requirements-update`: `just-check.log` shows `requirements-lint passed`; that recipe runs the check modes of the three update steps (`requirements_log.py --check`, `okfreq lint --check`, `okfreq update-coverage --check`, `justfile` lines 283 to 299), so an update has nothing left to write.
- `just check`: `just-check.log` ends `check: passed`; handoff note `before first push at a740de45f: just check: pass`.
- Changelog: the added line in the diff.
- Review: note `move 27cd6f6..a740de4 (clean rebase) inspector approved at a740de45f`; `git range-diff 4a6f8481c^..4a6f8481c HEAD^..HEAD` gives `=` (same patch).
- CI: `gh pr checks 904`: every run check passes; `integration`, `acceptance`, `perf`, `stress` skipped.

D5 gaps, decisions, ticket: `verify.md` has no `UNVERIFIED` and no accepted failure; `before-after.md` names no pair left uncaptured. The three autonomous decisions are Q1 to Q3 of `02-answers.md`, none invented or dropped. No `issue:` line in the change folder. No internal reference, no `STALE` mark.

## Wording

Wording: Deliverables: "still refused (`hidden-path`, as for any name that starts with a dot)" -> "still refused (`hidden-path` below a folder the preview may read, as for any name that starts with a dot; an include outside the document folder stays `resource-outside-root`)"
Wording: Test plan: "Review: approved, at a740de4 (carried from 4a6f848)" -> "Review: approved, at a740de4 (carried from 4a6f848: clean rebase, same patch)"
