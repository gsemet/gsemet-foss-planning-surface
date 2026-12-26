# CR-685 page-scans: description pass

Result: VERIFIED (the posted body of PR 813)
Head: f6405220325c1e2e89a7bc7972507c7194d55352
open: none

## Checks

All judged at f640522. Posted text read with `gh pr view 813`. It equals `work/pr-body.md`, apart from one trailing blank line.

- Head and base: `headRefOid` f6405220, the head `verify.md` names. `gh api .../compare/<base branch>...f6405220`: ahead 2, behind 0, merge base 0a076aa7, 19 files. PR 807 is open with head 0a076aa7.
- Rendering: `body_html` from the forge has the eight sections' headings, the table, the Mermaid block and seven checked boxes. The Mermaid source was read, not drawn. No image.
- Diff: `git diff 0a076aa7..f6405220` read for `src/`, `CHANGELOG.md`, `CONTRIBUTING.md`, `test/build`, `test/integration`, `test/probe`, and in part for `requirements/`. Summary, Changes, diagram, Impacts and Blast radius match it. The kept-figures claim matches `addLaterFigures` and `measureFailures`.
- Figures, commits, patch id, document, machine: as in `verify.md` C8. Campaign total, launches and samples: C9.
- Known gaps: the loaded machine and the two methods (C8), the freezes and `blankRunHosts.ts` (C10), `finishMoveRefusal`, the Enter and Escape timing, the unit-only budget cut and the short launch after the last change (`work/coder/r3.md`, `work/gates/r3-launch.log`) are all given. No `UNVERIFIED` claim, no failed claim, no `before-after.md`.
- Test plan boxes: tests (C1 to C3, C5); requirements (C11; `just requirements-lint` runs `update-coverage --check` and `lint --check`, and ends `0 files would change`); changelog (diff, C10); local gates (`work/gates/check-f6405220.log` ends `check: passed`; `out/reports/check/unit.log`: 8423 pass, 0 fail, 74 skipped); Review (log: r3 approved at 0a076aa, committed as f6405220); Verified (`verify.md`); CI (`gh pr checks 813` run again: every job that ran passes, the real VS Code jobs are skipped).
- Decisions and ticket: the one autonomous decision (the measures joined the campaign) follows the specification's condition and is proven by C9. No `issue:` ticket (origin: verbal).
- No `STALE` mark, no internal reference outside Internal references.
