# Verification of CR-593

Head: c09fbf1fa6d6c79b376f358b43f037a11214cc54

PR https://github.com/gsemet/markdown-okf-schema-studio/pull/680, base `main` (`origin/main` 12fa1adb).
`git ls-remote` gives c09fbf1f for the branch, `gh pr view 680` gives the same `headRefOid`; the PR is
a draft, MERGEABLE, 2 commits above `origin/main`. Worktree clean before and after
(`git status --porcelain` empty). Commands run in the worktree; logs under `work/verifier/`.
All claims are judged at c09fbf1 unless one says `carried from`.

## E1, report: proven

- `git ls-files docs/performance`: only `docs/performance/2026-12-11-performance-analysis.md`.
- First lines: "Campaign of 2026-12-11 on commit `c0d08b2fbf665b5f54eb7c2d3c3d2ddf57bacdfa`", machine,
  VS Code, extension, PlantUML engine, load 0 to 32 %.
- `git cat-file -e c0d08b2f...^{commit}`: found; `git merge-base --is-ancestor c0d08b2f origin/main`: yes.
- `git diff --no-index --word-diff=plain <study 04-study-report.md> <report>`: three hunks, the four edits
  listed in the PR body (header line; generator path; replay and aggregation sentences; the profile
  command) and no other.
- Header figures against the report's own text: machine, VS Code and extension are in its lines 32-35;
  its per-launch load list (500 kB 27, 8, 9; 2 MB 2, 13, 3; editing 3, 15, 11; profiles 2, 32; variants
  0 to 26) has minimum 0 and maximum 32.
- Search of the report for `experiments`, `changes/`, `3-done`, `4-batch`, `work/`, `planning`,
  markdown links and `brief`: none (only "CR 592", "CR 591" and the file name `renderWorker.ts`).

## E2, not on the site: proven

`red-c09fbf1.log`, `probe-c09fbf1.log` (`node --import ./scripts/register-myst-patches.mjs`):

- site, package, generator and campaign tests at head: all pass, exit 0.
- `renderedMarkdownFiles()` at head: `docs/performance pages: [] | settings: true | how-we-test: true`.
- the same with the predicate stubbed to false (`-r no-predicate.js`):
  `docs/performance pages: [ 'docs/performance/2026-12-11-performance-analysis.md' ]`, and the new test
  "a performance report under docs/performance is not a site page" fails (exit 1).
- `package-contract.test.js` reading the `.vscodeignore` of `origin/main` (`-r base-ignore.js`):
  2 tests fail with ".vscodeignore must exclude docs/performance/**" (exit 1).
- `probe.js`: VSIX list of the packaging tool: 261 files, 0 under `docs/performance/`, holds
  `docs/user/settings.md`.
- SwRS-MDOKFSTUDIO-CORE-101 (S1, S2, derives from StRS-CORE-008), `@implements_req` on
  `isPerformanceReport`, `@tests_req` on its test, entry in `requirements/tiers/log.md`: read in the diff.

## E3, generator: proven

- `perfComplexDocument.test.js` (pinned bytes, counts, size band, two calls equal): 2 pass.
- `probe.js`, repository generator against the study's `01-perfComplexDocument.ts`: 500k (14 files),
  2m (50), diagrams (1), nesting (33), comments (2): same names, 0 differing files; digests 86725b6a,
  36efa232, f7ccadb1, 89a43d93, 4ba3bce9.

## E4, command, real flow on this PC: proven

Screen unlocked (no LogonUI process), no other test window or campaign process before the run.
Sentinel files written first in `out/reports/e2e/` and `out/reports/perf/`.

- `just perf-campaign --document 500k --journey comment` (`e4-c09fbf1.log`, default 3 launches):
  3 launches exit 0 (waits 204, 131, 21 s), `EXIT 0`, folder
  `out/reports/perf-campaign/20261211-150513-c09fbf1f/` holds `report.json` and `summary.md`.
- `report.json` commit `{sha: c09fbf1f...cc54, dirty: false}` = `git rev-parse HEAD`; `summary.md` names
  the same SHA; failures `[]`.
- Over threshold, printed with it, exit still 0: "Comment button to compose box | 100 | 117.5 | 191.4 |
  15 | yes", "Save to highlight (comment creation) | 500 | 1687.9 | 2735.2 | 15 | yes".
- No profile: 0 files named `*profile*` or `*.cpuprofile`; no `profiles` key in the 3 launch reports.
- Sentinels: same list, same modification time, same SHA-256 (8c794de4..., 34b1c366...).
- Home path or user name in `summary.md` and `report.json`: 0 hits. Summary saved as
  `evidence/e4-summary.md` (`cmp` equal to the run's file; 0 hits).
- `... --profile --launches 1` (`e4-profile-c09fbf1.log`): `500k-1` and `profile-500k` exit 0, `EXIT 0`,
  folder `20261211-151415-c09fbf1f/`; `report.json` `profiles.500k.comment` present, `summary.md` has
  "## CPU profiles of 500k" with host and preview hot spots; same SHA, 0 user or home hits, sentinels
  unchanged. Copy: `work/verifier/evidence/e4-profile-summary-c09fbf1.md`.
- Locked screen, real recipe (`STUDIO_SCREEN_LOCKED=1`): exit 3, no new report folder.
- `pytest test/build/test_perf_workflows.py`: 22 pass, 5 of them for `perf-campaign` (arguments handed
  over, exit code passed on, locked screen exit 3 before anything, other reports kept).
- Failed launch or measure gives exit 1, over threshold keeps exit 0, profile only on request:
  `perfCampaign.test.js` (stub launcher), all pass.
- Supplementary, not asked by E4: every journey and a 2-minute session on 500k ran with exit 0
  (`all-journeys-run.log`, `evidence/all-journeys-summary.md`). carried from c2f9f0e: `git diff c2f9f0e
  c09fbf1` on the campaign, generator, launcher and `test/shared` files is empty; the justfile differs only
  in the `release-tests` list (`main` also moved `src/` since).

## E5, no CI change: proven

`git diff origin/main...HEAD -- .github/ test/shared/perfKpi.ts`: 0 lines. The `ci-perf` and `perf-kpi`
recipes are identical to `origin/main`. `git diff --name-only origin/main...HEAD -- src/`: 0 files.

## E6, no personal data: proven, with the one hit the body states

- The body's search command, run as posted: one line, the generated `default_owner_email` field of the
  new SwRS (1134 of 1134 SwRS files on `origin/main` carry that field).
- Added lines holding the login or home folder name: that same line only.
- `security-scan: passed for commit c09fbf1f... (blocking findings 0, failures 0)`
  (`work/gates/preflight-c09fbf1.log`).

## E7, gates: proven

- `work/gates/preflight-c09fbf1.log`, first line `c09fbf1fa6d6c79b376f358b43f037a11214cc54`: `check: passed`
  (all 15 steps), `ci-static: passed`, `security-scan: passed`, `ci-security: passed`, `exit 0`. On
  Windows the other stages are skipped and CI runs them. Not rerun.
- First run (`preflight-c09fbf1-flake.log`): one failure, `test_review_skill.py::
  test_watch_prints_only_the_changed_file` (751 passed), a file this CR does not change.
- `just requirements-update`: exit 0, `git status` empty, 0 diff lines (`requirements-c09fbf1.log`).
- `okfreq validate requirements --check-links`: exit 0; its W2 warnings name other requirement files,
  none this CR changes.
- `gh pr checks 680`: checks, report, security, static, static-windows, viewer-graph, visual,
  visual-2, visual-3, visual-4, visual-scope pass; stress, pages, gallery, integration, release,
  release-check, acceptance, perf, tag-release, toc-loop skipped (not counted green). None fails.
- Gates list: `chantier handoff CR-593`; the project names no long gate in `chantier.yaml`.

## PR description (as posted at c09fbf1)

Rendered HTML (`gh api ... full+json`): the 9 sections, the Mermaid block and both code blocks render;
no image. Compared with the diff and proofs:

- Deliverables, Changes, Impacts, Blast radius: match the diff (report, generator, campaign, launch mode,
  site and VSIX exclusion, SwRS-CORE-101 and TRUST-092, five audited baseline entries: one stub SHA at
  `perfCampaign.test.ts:67`, four digests in `perfComplexDocument.test.ts`; documentation).
- "Same bytes as the study's": E3. The four report edits: E1. "Exclusion tests fail without their
  change": E2.
- Autonomous decisions: the study's separate 2 MB editing launches are in its `05-README.md`; the other
  three are in the code.
- Known gaps: contributing link rewritten to
  `https://github.com/.../blob/main/docs/performance/2026-12-11-performance-analysis.md` (`probe.js`);
  admonition stacks 12 and 48, `admonitions += 3` each (36, 144); search: E6. Spec section 2 ("no link
  points to docs/performance/") and section 5 (CONTRIBUTING links the report) pull apart here; the body
  states the result, nothing is dropped.
- Test plan: Local gates (E7), Review (log: "move 8809b06..c09fbf1 (conflict) inspector approved at
  c09fbf1fa6d6..."), CI green (E7).
- `**UNVERIFIED:**` three-launch summary not quoted: true as posted. The run now exists. Remaining for the
  Driver: quote `evidence/e4-summary.md` in the body (spec E4) and drop that line.
- No `issue:` line in the CR.

Wording: Test plan: "the site and package exclusion tests fail without their change" -> "the site and package exclusion tests fail without their change (at `c09fbf1`)"
Wording: Test plan: "markers in code and tests, `just requirements-update`" -> "markers in code and tests, `just requirements-update` leaves no diff at `c09fbf1`"

## Not shown

Linux and macOS; real lock detection on Windows (the exit 3 uses `STUDIO_SCREEN_LOCKED`); the whole
one-hour campaign. All are outside the spec's evidence or stated in the body.

## Host

Both campaign runs were host background commands that ended with exit 0; no test window or campaign
process is left. The two sentinel files and their then-empty folders were removed.

VERIFIED
