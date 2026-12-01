# CR-521 rebase onto origin/main

- Branch `chantier/batch-11/cr-521-source-panels-under-diagrams-and-charts-`, 6 commits.
- Base: `d3fb82d9bc5336911bb4c6993b328188be59ba89` (CR-522), previous base `6b1dd90d`.
- Head before: `33438a175acb3ae7777e9039ab62601c74c12e80`.
- Head after: `31251f74b6bdd5b491d7ed8a4f277ce123e5148c`. Not pushed.

| Before | After | Subject | Conflict |
| --- | --- | --- | --- |
| 36cd7948 | d74b8375 | feat(render): show a figure's source only when it fails to draw | 2 hunks |
| e78c1b2c | d657e8eb | test: check that a drawn diagram does not show its source | none |
| 0afb09dc | b95208f9 | fix(render): keep the source of a PlantUML syntax error | none |
| 8042208a | cbb89f82 | fix(render): show the source of an EBNF grammar that fails to draw | none |
| b18648bf | 23f6b31d | fix(render): find a PlantUML error picture by the words it writes | none |
| 33438a17 | 31251f74 | fix(render): show the source when a suffixed PlantUML block fails | none |

## Conflicted hunks (commit 36cd7948)

### `CHANGELOG.md`, `## Unreleased`

- Base side: the CR-522 line (Videos page, PR #555). Branch side: the CR-521 line (source section only
  under a failed figure).
- Choice: both lines kept as written, CR-522 first, CR-521 appended at the end of the list
  (`release-process.guidelines.md`, step 2: appended at the end; a rebase conflict keeps both lines).
- Commit e78c1b2c then added `, PR #553` to the CR-521 line without conflict.

### `requirements/tiers/log.md`, under `## 2026-11-27`

- Base side: the subsection "The published site has a video gallery" (CR-522). Branch side: the
  subsection "Source panels show only under a figure that failed (CR-521)".
- Choice: both subsections kept as written under the single date heading, a blank line between them,
  CR-521 above CR-522 (the later change on top, as CR-522 sits above CR-517 there).
- The four later bullets of the CR-521 subsection (commits 3 to 6) applied inside it.

## Checks of the rebase

- Only these two files were changed by both sides.
- The added and removed lines of every other file are identical before and after the rebase.
- No conflict marker left; no file of the branch starts with a BOM; the two resolved files stay LF.
- Seen, not changed: the CR-521 bullet "after a fourth verification (2026-12-01)" sits under the
  `## 2026-11-27` heading, as it did before the rebase.

## Gates at 31251f74b6bdd5b491d7ed8a4f277ce123e5148c

Fast gate: `just check`, exit 0, no failing line (`work/gates/rebase-check.log`). Node tests: 56 of
56, 5577 of 5584 with 7 skipped and 0 failed, 116 of 116; pytest: 298 passed.

Completion gate: `just preflight`, exit 0, `ci-static: passed` (`work/gates/rebase-preflight.log`).
No merge commit in 6 commits; npm audit 0 vulnerabilities; same tests, 0 failed, with one more skip
(5576 passed, 8 skipped): the use case map test found no requirements report, which preflight's clean
step removes. On Windows, preflight skips the visual, viewer-graph, integration, acceptance, report
and gallery stages; CI runs them.

`just requirements-update`, exit 0: 0 files, 0 indexes and 0 projections updated; `git status` clean
(`work/gates/rebase-requirements-update.log`).
