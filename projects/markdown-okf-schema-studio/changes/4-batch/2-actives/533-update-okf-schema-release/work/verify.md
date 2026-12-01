# Verify CR-533 "Move the requirements tooling to okf-schema 0.19.0"

Head: e7e1ec1dcef03161995ff17fad31bcb289847e3f

PR: https://github.com/gsemet/markdown-okf-schema-studio/pull/562 (draft, base main). Worktree clean at the head
(`git status --short` prints nothing). All claims below are judged at e7e1ec1d unless said otherwise.

Visible change: none (a dependency bump of a development tool); no before/after image is due.

## 0. The pushed head is the head under test (e7e1ec1d)

- `git rev-parse HEAD` in the worktree: `e7e1ec1dcef03161995ff17fad31bcb289847e3f`.
- `gh pr view 562 --json headRefOid`: `e7e1ec1dcef03161995ff17fad31bcb289847e3f` (same), `isDraft` true, base `main`.

## 1. The diff holds only the specifier, the lock entry and the log entry (e7e1ec1d)

- `git diff --stat origin/main..HEAD`: 3 files, `pyproject.toml | 2 +-`, `requirements/tiers/log.md | 7 +++++++`,
  `uv.lock | 8 ++++----` (12 insertions, 5 deletions).
- `git diff origin/main..HEAD -- pyproject.toml`: only `requirements = ["okf-schema>=0.18.1"]` becomes `>=0.19.0`.
- `git diff origin/main..HEAD -- uv.lock`: only (a) the `requires-dev` specifier `>=0.18.1` to `>=0.19.0`, (b) the
  `okf-schema` entry `version = "0.18.1"` to `"0.19.0"`, (c) its sdist line (0.19.0 tar.gz, sha256 a17ed1f6...) and
  (d) its wheel line (0.19.0 py3-none-any, sha256 6b7fa9c8...). The `dependencies` of the entry (click, jsonschema,
  pyjson5, ruamel-yaml) are unchanged context lines: no other package moves.
- `just check-no-merge-commits`: `passed (1 commits since origin/main, no merge commit)`.

## 2. The installed package is 0.19.0 (e7e1ec1d)

`uv run --no-sync --group requirements python -c "import importlib.metadata as m; print(m.version('okf-schema'))"`
prints `0.19.0`.

## 3. `just requirements-lint` (e7e1ec1d)

- `just requirements-lint`: exit 0. Line 2 of its output: `1231 requirements, 0 errors, 35 warnings`
  (validate and lint each print the 35 W2 lines; 70 W2 lines in total, all code W2, no other code).
- Baseline, a detached worktree of origin/main at `0e7bcf5fd5207d50743015c209518304df32fa0a` (removed afterwards),
  `uvx --isolated --python 3.12 --from okf-schema==0.18.1 okfreq validate requirements --check-links --project-root .`:
  exit 0, `1231 requirements, 0 errors, 26 warnings`; 26 W2, 0 of them in `index.md` or `log.md`.
- At the head, the W2 in `index.md` or `log.md` are exactly 9 per pass: 3 in `requirements/tiers/log.md` and 6 in
  `requirements/tiers/swrs/palette-slash/index.md`; the other 26 are on SwRS bodies (BLOCK-069, GFM-016, GFM-018,
  PALETTE-004, -039, -092, -109, -153, -203, -217, -264), the same count as the baseline. 35 = 26 + 9: matches the
  spec's list; no finding unexplained.
- Rest of the target at the head: `0 indexes would change`, `0 requirement OKF projections would change`,
  `0 files would change`, `main paths: 96 StRS checked, 625 SwRS citations, all valid`,
  `use case diagrams: 94 StRS checked, all parse (Mermaid 12.2.0)`.

## 4. `just requirements-update` leaves nothing changed (e7e1ec1d)

`just requirements-update`: exit 0 (`0 indexes updated`, `0 requirement OKF projections updated`). Then
`git status --short` prints nothing (the log entry is committed, nothing else moved).

## 5. `just requirements-report` and `okfreq status` (e7e1ec1d)

- `just requirements-report`: exit 0. `out/reports/requirements/requirements-report.json` `generated_by` is
  `{'tool': 'okfreq', 'version': '0.19.0', 'command': 'okfreq generate-report'}`.
- `okfreq status requirements` at the head (`uv run --no-sync --group requirements okfreq status requirements`) and on
  origin/main with 0.18.1 (`uvx ... okfreq status requirements`, detached base): both exit 0, `cmp` reports them
  byte-identical (1231 requirements; proposed 544, approved 15, deprecated 66, superseded 606; errors 0).
- `git status --short` after the report: nothing (`out/` is ignored).

## 6. The log entry (e7e1ec1d)

`requirements/tiers/log.md` lines 3 to 11: the entry `### okf-schema 0.19.0 for the requirement checks (CR-533)` sits
under `## 2026-12-01` (the first section), at the top; its text is the spec's wording (Reason line, the bump bullet,
the 9 new W2 bullet). It contains no Markdown link or image syntax (only inline code of file names and versions);
confirmed by the lint above: the log.md W2 count is 3, the same as the spec's list, so the entry added none.

## 7. The PR body and the commit message (e7e1ec1d)

`gh pr view 562 --json title,body` read against `.github/pull_request_template.md` and `pull-request.guidelines.md`:
- Title `build: move the requirement checks to okf-schema 0.19.0`; sections present in template order: Summary,
  Deliverables, Changes, Impacts, Blast radius, Test plan, Known gaps, plus "Autonomous decisions" and "Internal
  references".
- Impacts: one "No visual change" line with the reason, then explains the 9 new W2 (3 in `log.md`, 6 in the
  `palette-slash/index.md` summaries), the 26 older ones, and that no target runs `--strict`.
- The body matches the diff: the table of files, the 26 to 35 warnings (checked in claim 3), the lock holding only the
  okf-schema entry (claim 1). `CR-533` appears only in "Internal references"; no other CR number in the body.
- Ends with the `Generated with Claude Code` line the attribution reminder asks for.
- Test plan: gate boxes (local gates, Review, CI green) unchecked while the PR is a draft; Changelog "no user-facing
  change (a build change)" matches the spec (no CHANGELOG line for `build`).
- Commit `git log -1 --format=%B`: subject `build: move the requirement checks to okf-schema 0.19.0` (55 columns, type
  `build`, no scope), body lines 66, 68, 33 columns (all at most 79), trailer `Assisted-by: Claude:Sonnet-5.5`, no
  `Co-Authored-By`. A single commit since origin/main.

## 8. CI at the head and the gate (e7e1ec1d)

- `gh pr view 562 --json statusCheckRollup` at `e7e1ec1dcef03161995ff17fad31bcb289847e3f`: `static` SUCCESS,
  `static-windows` SUCCESS, `visual` SUCCESS, `visual-2` SUCCESS, `viewer-graph` SUCCESS, `report` SUCCESS,
  `checks` SUCCESS; SKIPPED (not counted green): `release-check`, `toc-loop`, `perf-547`, `integration`, `acceptance`,
  `stress`, `gallery`, `tag-release`, `release`, `pages`.
- Long gate: the project's chantier.yaml has no long gate, so `gate` is not available. I did not run `just preflight`
  myself. I read the Driver's log `work/scratch/preflight-e7e1ec1d.log` (named for the head; its first line is
  `rm -rf out .artifacts`, it does not name a SHA): its last lines are `ci-static: passed`,
  `preflight: visual, viewer-graph, integration, acceptance, report and gallery stages skipped on Windows; CI runs them`,
  `exit=0`. The same checks ran in CI `static` and `static-windows` at the head (green above). The Driver's `just check`
  re-run log `work/scratch/check-e7e1ec1d-run2.log` ends on the green `check:diagrams` line; the first run's flake is
  unrelated (a session unit test) and filed by the Driver. I ran the requirement part of `check` (claim 3) and
  `check-no-merge-commits` myself.

## Notes

- No finding outside the CR. The first-pass spec check of 9 new W2, the unchanged `okfreq status` and the 0.19.0 report
  version all match the spec's "Measured effect" table.

VERIFIED

## Description pass (e7e1ec1dcef03161995ff17fad31bcb289847e3f)

Judged at e7e1ec1d: `gh pr view 562 --json title,body,headRefOid,isDraft` (headRefOid is e7e1ec1d, draft true), read
against `git diff --stat origin/main..HEAD` (3 files: pyproject.toml, requirements/tiers/log.md, uv.lock), the log.md
entry, `.github/pull_request_template.md` and `.agents/guidelines/pull-request.guidelines.md`. Gates not re-run.

- Template sections: Summary, Deliverables (before/after tables), Changes, Impacts, Blast radius (Grade 1 with a
  reason), Test plan, Known gaps, then Autonomous decisions and Internal references. All filled, none left at a comment.
- Impacts: "No visual change" with its reason, then the 9 new W2 explained: 3 in `requirements/tiers/log.md`, 6 in
  `requirements/tiers/swrs/palette-slash/index.md` (3 + 6 = 9; 26 + 9 = 35). Matches claim 3 above (0.18.1: 26,
  0.19.0: 35, 0 errors, 1231 requirements) and the log.md entry (4 PALETTE ids).
- "Autonomous decisions" exists (two decisions).
- `CR-533 (batch-11)` appears only under "Internal references", just before the Claude Code line; no planning path.
- Test plan ticks: Requirements (claim 4, no change after `just requirements-update`); Changelog "No user-facing
  change (a `build` change)"; Local gates (claims 3, 4, 5, 8 and the Driver's note: `just check` pass on re-run,
  `just preflight` pass); Review (note: r1 inspector approved at 0e7bcf5, committed as e7e1ec1d); CI green, the six
  jobs named are SUCCESS in `gh pr view 562 --json statusCheckRollup` (static, static-windows, visual, visual-2,
  viewer-graph, report), the real VS Code jobs SKIPPED as the body says. The "New or changed tests" box is unticked
  with the reason "none, a dependency bump", which is accurate (no test file in the diff).
- Changes/Deliverables match the diff: specifier, lock entry only, one log entry; no skill refresh (log.md says so).

Failed claims: none.

VERIFIED
