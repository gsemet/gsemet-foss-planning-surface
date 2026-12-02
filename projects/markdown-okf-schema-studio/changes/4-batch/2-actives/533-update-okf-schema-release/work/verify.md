# Verify CR-533 "Move the requirements tooling to okf-schema 0.19.0"

Head: efcacbf8235b3d4aab4634311fe3d6bcd523226e

Restack check: old head e7e1ec1d (verified before, notes kept below as "earlier judgment"), now rebased onto abd7bc9c
(conflict in `requirements/tiers/log.md`) then onto 35b1e0dd (cross-spawn lockfile bump). PR 562, draft, base main.
Visible change: none (a dependency bump of a development tool); no before/after image is due.

## 0. Head and base (efcacbf8)

- `git rev-parse HEAD` in the worktree: `efcacbf8235b3d4aab4634311fe3d6bcd523226e`; `gh pr view 562 --json headRefOid`:
  same; `isDraft` true; `mergeable` MERGEABLE, `mergeStateStatus` CLEAN.
- `git rev-parse origin/main` (after `git fetch`): `35b1e0dd3c4a136495cec6eb0935a23221d15df1`; `git merge-base HEAD
  origin/main`: the same SHA, so the head contains origin/main.
- `git status --short`: nothing, at start and after every command below.

## 1. The diff holds only the specifier, the lock entry and the log entry (efcacbf8)

- `git diff --stat 35b1e0dd HEAD`: 3 files, `pyproject.toml | 2 +-`, `requirements/tiers/log.md | 7 +++++++`,
  `uv.lock | 8 ++++----` (12 insertions, 5 deletions): the same shape as at e7e1ec1d.
- `git diff 35b1e0dd HEAD -- pyproject.toml uv.lock`: `okf-schema>=0.18.1` to `>=0.19.0` in `pyproject.toml`; in
  `uv.lock` only the `requires-dev` specifier, the okf-schema `version = "0.19.0"`, its sdist line
  (sha256 a17ed1f6...) and its wheel line (sha256 6b7fa9c8...). Nothing else moves: the cross-spawn bump of 35b1e0dd
  is in `package-lock.json`, in the base, not in this diff.
- `just check-no-merge-commits`: `passed (1 commits since origin/main, no merge commit)`.
- `git log -1 --format=%B`: subject `build: move the requirement checks to okf-schema 0.19.0`, trailer
  `Assisted-by: Claude:Sonnet-5.5`, one commit.

## 2. The installed package is 0.19.0 (efcacbf8)

`uv run --no-sync --group requirements python -c "import importlib.metadata as m; print(m.version('okf-schema'))"`
prints `0.19.0`.

## 3. `just requirements-lint` (efcacbf8)

- `just requirements-lint`: exit 0. Output: `1231 requirements, 0 errors, 35 warnings` (validate); then lint:
  `0 indexes would change`, `0 requirement OKF projections would change`; update-coverage: `0 files would change`;
  `main paths: 96 StRS checked, 625 SwRS citations, all valid`; `use case diagrams: 94 StRS checked, all parse
  (Mermaid 12.2.0)`. Only code W2 appears (70 W2 lines for the two passes).
- W2 in `index.md` or `log.md`: 6 lines for `requirements/tiers/log.md` and 12 for
  `requirements/tiers/swrs/palette-slash/index.md` over the two passes, so 3 and 6 per pass: 9 new warnings, 26 + 9 = 35,
  the spec's list and the PR body's count. No finding unexplained. The conflict resolution in `log.md` did not add a
  link example (the 3 in `log.md` are the old entries named in the spec).

## 4. `just requirements-update` leaves nothing changed (efcacbf8)

`just requirements-update`: exit 0, `0 indexes updated`, `0 requirement OKF projections updated`; `git status --short`
prints nothing afterwards.

## 5. `just requirements-report` and `okfreq status` (efcacbf8)

- `just requirements-report`: exit 0; `out/reports/requirements/requirements-report.json` `generated_by` is
  `{'tool': 'okfreq', 'version': '0.19.0', 'command': 'okfreq generate-report'}`; `git status --short` nothing.
- `uv run --no-sync --group requirements okfreq status requirements` (0.19.0) and `uvx --isolated --python 3.12 --from
  okf-schema==0.18.1 okfreq status requirements` (0.18.1) on the same head files: both exit 0, `cmp` prints nothing
  (byte-identical): 1231 requirements, proposed 544, approved 15, deprecated 66, superseded 606, errors 0.

## 6. The log entry (efcacbf8)

`sed -n 1,16p requirements/tiers/log.md`: `### okf-schema 0.19.0 for the requirement checks (CR-533)` under
`## 2026-12-01`, first section, at the top, followed by the CR-531 entry from main (the conflict is resolved with both
entries and no text lost). The CR-533 entry has the spec's Reason line and its two bullets, and no Markdown link or
image syntax (confirmed by the 3 W2 of `log.md` per pass in claim 3, unchanged).

## 7. The long gate and CI at the head (efcacbf8)

- The project's chantier.yaml has no long gate, so `gate` is not available. I did not run `just preflight`. Log
  `work/preflight-efcacbf-2.log`: first line `rm -rf out .artifacts` (it does not name a SHA; the file is named for
  efcacbf), last lines `ci-static: passed`, `preflight: visual, viewer-graph, integration, acceptance, report and
  gallery stages skipped on Windows; CI runs them`, `exit 0`.
- `gh pr checks 562` (run 46773014200, head efcacbf8 per `headRefOid`): `checks`, `report`, `static`, `static-windows`,
  `viewer-graph`, `visual`, `visual-2` pass; `acceptance`, `gallery`, `integration`, `pages`, `perf-547`, `release`,
  `release-check`, `stress`, `tag-release`, `toc-loop` skipping (not counted green; skipped on a pull request).

## 8. The PR description at the head (efcacbf8): re-judged, holds

- `gh pr view 562 --json headRefOid,isDraft,mergeStateStatus,title,body`: head `efcacbf8235b3d4aab4634311fe3d6bcd523226e`
  (the worktree's HEAD), draft true, CLEAN, title `build: move the requirement checks to okf-schema 0.19.0`.
- The live body diffed against `work/pr-body.md` (CR normalised): identical (`SAME`). `grep -n e7e1ec1` on the live body:
  no match. Test plan lines now read `Local gates at efcacbf`, `Review: approved, committed as efcacbf (restacked twice
  onto main; ...)`, `CI green at efcacbf: static, static-windows, visual, visual-2, viewer-graph and report`.
- Each is backed at this head: local gates by claims 3, 4, 5 and the preflight log (claim 7: `ci-static: passed`,
  `exit 0`; `just check` runs inside `ci-static`); CI by `gh pr checks 562` (run 46773014200, head efcacbf8, the seven
  jobs named pass, the rest skipping as the line says). The review wording is the driver's claim about the Inspector
  approval of the move (approved at 0e7bcf5f, restacked since with no code change in the diff, claim 1).
- Counts 26 / 35 / 9, Impacts, Deliverables, Changes: unchanged and matching claims 1 and 3.

## Earlier judgment (carried)

carried from e7e1ec1: the PR title, the template section order, the "No visual change" Impacts line, the "Autonomous
decisions" and "Internal references" sections (CR-533 only there), the Changelog box "no user-facing change (a build
change)", the unticked "New or changed tests" box with its reason (no test file in the diff: `git diff --stat` above
shows none): the diff and the body text outside lines 73 to 78 are unchanged by the restack.

VERIFIED
