# CR-715 investigation
- Gaps: ZERO on worktree HEAD 5d026487 and on the base tip 191779a8. No gap commit (C16 "none"), no stop.
- The 14 changes of depends.json are all in the base.
- Smallest change: switch the mode, new check + recipe lines + tests, waiver in frame.ts, requirements and docs.
- Risk "Base moved": CR-709 was rebased after the worktree was made; rebase onto 191779a8 first.
- Risk "Two counts of covered": CLI report will say 106/108, the site 108/108.
- Risk "Docs are test input": how-we-test drift test and edit equality corpus.
open: none

## Gap count
Method: `okfreq trace requirements --json` plus frontmatter (`count_gaps.py`; lists in `gaps.txt` for 5d026487 and `gaps-191779a8.txt` for the tip; all lists are empty). Live = lifecycle neither deprecated nor superseded.

| | 5d026487 | 191779a8 |
| --- | --- | --- |
| Live StRS / paths / waived | 108 / 184 / 0 | 108 / 184 / 0 |
| Paths with no "Tested by" | 0 | 0 |
| Paths with no "Accepted by" | 0 | 0 |
| StRS with no `scenarios:` | 0 | 0 |
| Live SwRS (retired, exempt) | 644 (2, 4) | 644 (2, 4) |
| Scenarios declared (non-exempt) | 3364 (3356) | 3366 (3358) |
| Non-exempt scenarios with no test | 0 | 0 |

- No path is tested only under `test/integration/`. No live non-exempt SwRS lacks both scenarios and a marker. The 4 exempt SwRS have no untested scenario either.
- Control: the same script on a trace with the `test/walks/` and acceptance markers removed reports 166 and 104 paths, so it does detect gaps.
- So there is no gap from outside the series and none owed by a series change; `git log -S` had nothing to attribute.

## The 14 changes (all ancestors of HEAD)
trust 730085f4, delivery 4d811acb, diagrams 5d1a6de1, editing 3a72abf0, embed ef8600c1, frontmatter 927ab0e3, gfm f341e193, markdown-extensions b4ad6197, myst 29a0c903, preview 780c0c27, review cb40843d, tables f114540c, workspace f0b28945: all in `origin/main` (c83b8613). scenarios-editing 4e2742f4: in the base, not in `origin/main` (CR-709, still open; e73e8585 on the rebased branch).

## okfreq in strict mode (throwaway copy of 5d026487, since removed)
`validate`, `update-coverage`, `lint --check`, `validate` again: all exit 0; only W2/W12 warnings, no W003/W004. `update-coverage` changed only the 108 StRS (`tested_in_files`, `accepted_in_files`); no SwRS. CLI report: "StRS paths: tested 184/184, accepted 184/184". Matches the spec's "State", apart from the point under "Two counts of covered". `just dev` was run in the worktree; worktree left clean.

## Files and entry points
- `requirements/config.yml:8` mode; then `just requirements-update`.
- `scripts/check_scenario_coverage.py` (new; model: `scripts/check_main_paths.py` for frontmatter and config reading), `@implements_req` new SwRS.
- `justfile`: recipe `requirements-lint` (line 281; after `check_requirement_wording.py`: `mkdir -p out/reports/requirements`, `{{ okfreq }} trace requirements --json > <own file>`, the script) and `release-tests` (line 311, add the test file).
- `test/build/test_check_scenario_coverage.py` (new).
- `test/site/requirementsSite/frame.ts`: new function, called in `pageDocument` for level `use-case` (as `homeBody` for the home). okfreq's row is in `okf_schema/okfreq/html_pages.py` `_declared_section` (line ~890): `div.path-row > p.path-name (WAIVED_TAG ' <span class="tag waived">waived</span>') + div.cols > section "Tested by <small>N</small>" + section "Accepted by <small>waived</small>"`. Detect the waived path by the tag that ends `p.path-name` (the title is escaped), require both columns, else throw with the use case ID.
- Tests: `okfreqChunks.test.ts` (bundle `waivedAcceptancePaths`, line 113; keep the assertions on okfreq's body), `frame.test.ts`, `chunks.test.ts:149` (each path, each column, a file or the waiver).
- Requirements: new SwRS (`okfreq new`, scope delivery, from StRS DELIV-002); DELIV-036 (description, statement, S2, verification notes); DELIV-001 S5 (line 97: name the former mode); `tiers/log.md`.
- Docs: `docs/how-we-test.md` (line 8 intro, 428 mode line, lint commands ~438-460, section at 506, "Keeping this page current" ~529); `requirements/guidelines/project.guidelines.md` (~494 mode, ~524 "What is not enforced yet", "Benches", "During a change"); `CONTRIBUTING.md` ~712-716; `.agents/glossary/common.md:146`; `AGENTS.md` "Main targets".
- Commits: waiver (frame.ts, its tests, DELIV-036), then the switch with the check, SwRS and docs.

## Risks
### Base moved
`chantier/batch-16/cr-709-...` is now 191779a8; this worktree is on the former tip 5d026487. The new commits add perf work and scenarios (EDIT-049, PREVIEW-042, PREVIEW-058); counted on the tip: still zero. Rebase before the first commit, then `just requirements-update`. Recount if it moves again.

### Two counts of covered
Superseded GFM-004 and GFM-012 still `derives_from` GFM-001 and PREVIEW-001. okfreq's CLI/JSON report counts retired SwRS as targets, so those two StRS stay "missing" there (106/108; `just requirements-report`). The site recomputes without retired ones (`html_model.py` `use_case_tested`, line 647), so C10 holds: 108/108. Take the figures of `log.md` and the pull request from the site; do not edit the retired requirements.
Before the switch the site should read 104/108 (DELIV-002, TRUST-005, TRUST-006, WORK-001, the parents of the 4 exempt SwRS): inferred from code and the current CLI report, not rendered. Paths are already 184/184 before.

### Docs are test input
- `test/site/howWeTest.test.ts` reads the recipe: the page must name `okfreq trace` and `scripts/check_scenario_coverage.py` in code spans, carry the new mode line, and drop the section.
- `docs/how-we-test.md` is in `SHIPPED` of `test/page/editEqualityCorpus.ts:329` and in `scripts/equality-scope-paths.txt`: CI runs `equality` (4 shards), and the edited paragraphs are picked by position, so removing a section changes which are edited.

### Smaller
- `okfreq trace` took about 39 s on this machine (spec: 4 s in CI); it is added to `just check`.
- The `<s>` of the last line: say which count it is (all tested scenarios 3366, or non-exempt 3358) so C3's independent count compares like with like.

## Questions for the user
None.

## Evidence plan
Kind: tooling, requirements and docs, plus a site view that changes only for a waived use case. Nothing under `src/`.
- Check (C1, C4, C5): before, a removed marker passes `requirements-lint`; after, on a throwaway copy (in `work/scratch`, `git archive`), after `requirements-update`, it fails naming file, ID and scenario. Text output, no image.
- Waiver (C7): scratch bundle `waivedAcceptancePaths` through `runOkfreq`, then `writeRequirementsPages` (`write.ts`), Playwright Chromium screenshot of a use case page; before (base frame) "Tested by" shows 1 or 0, after "waived" and the reason, both use cases.
- Real site (C9, C10): `just requirements-chunks`, `viewer-graph` tests, screenshot of the home figures. Crop to the page: no address bar, user name or home folder.
- Cannot be shown: GitHub Pages before the next release; a waived page from the shipped requirements (none is waived).
