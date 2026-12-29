# CR-735 rebase of a6d27496 onto a006c707 (CR-715 head)
result: done, head 2308f5665efcbdb64e4117350c09df312901f03a, tree clean, not pushed
fast gate: the rules name none (`just check` not run: low memory, as ordered)
log check: `scripts/requirements_log.py --check requirements/tiers/log.md`: passed, after one blank line added
file size: `npm run check:limits`: passed (2212 files, 0 on the size baseline)
requirements lint: `just requirements-lint`: exit 0, no path or scenario refused (work/gates/requirements-lint-rebased.txt)
tests: `npm run compile` passed; `node scripts/node-test.mjs narrow` on blockBreakInContainer and mystScenarios: 39 pass, 0 fail
open: none

## CHANGELOG.md, "## Unreleased" (one hunk)
- HEAD side: the new entries of CR-731, CR-728, CR-725, CR-730 and CR-729 (two perf/fix lines for 729).
- CR side: the CR-735 `{code-cell}` fix line.
- Choice: every entry kept. CR-735 goes first, at the top of the list as in its own commit; the HEAD entries follow unchanged.

## requirements/tiers/log.md (auto-merged by merge=union, no conflict)
- The CR-735 entry sits last under the existing `## 2026-12-29`; the CR's own heading for that date was not repeated.
- It was glued to the last line of the CR-715 entry: one blank line added before its `###` heading.
- The CR-735 entry is complete (heading, reason, two bullets); no line of HEAD changed or lost.
