# CR-760 verification

Result: VERIFIED, C1 to C5 proven (PR 928, base main e1b587186, full pass)
Head: b66873f328de42d250856a3bdefe06f3305223eb
open: none

## Claims

Commands run in the CR's worktree. Paths below are relative to `work/`. `just requirements-lint`, `requirements-update` and `requirements-report` were run here under the one exception of the pass rule: the CR changes the tool that runs these checks. The test suite and `just check` were not run.

C1 verified at b66873f328de42d250856a3bdefe06f3305223eb: only `pyproject.toml` and `uv.lock` change, and in the lock only the four named lines.

- `git diff --stat origin/main...HEAD` (merge base = origin/main = e1b587186, also `main` on the forge): `pyproject.toml | 2 +-`, `uv.lock | 8 ++++----`, 2 files changed, 5 insertions, 5 deletions.
- `git diff origin/main...HEAD`: `pyproject.toml` `>=0.23.1` -> `>=0.23.2`; `uv.lock` specifier `>=0.23.2`, `version = "0.23.2"`, the okf-schema sdist line, the okf-schema wheel line. No other line.
- `uv lock --check`: `Resolved 134 packages`, exit 0.

C2 verified at b66873f328de42d250856a3bdefe06f3305223eb: lint passes with 0.23.2 installed, update leaves the tree unchanged.

- `uv run --no-sync --group requirements okf-schema --version`: `okf-schema, version 0.23.2`.
- `just requirements-lint`: exit 0; `757 requirements, 0 errors, 44 warnings`; `scenario coverage: 108 use cases, 184 paths tested and accepted, 0 waived; 3404 scenarios tested`; `use case diagrams: 108 StRS checked, all parse`. Log `verifier/evidence/c2-lint.log`.
- `just requirements-update`: exit 0; `0 indexes updated`, `0 requirement OKF projections updated`; `git status --porcelain` afterwards empty, `git diff --stat` empty. Log `verifier/evidence/c2-update.log`.

C3 verified at b66873f328de42d250856a3bdefe06f3305223eb: the JSON report differs only by its date and the tool version, 0.23.2.

- Same base: head and base differ only by `pyproject.toml` and `uv.lock` (C1), so both versions read the same requirements and sources.
- 0.23.1 from `uvx --python 3.12 --from "okf-schema[diagrams]==0.23.1" okfreq generate-report`, 0.23.2 from `just requirements-report` (locked, Python 3.12). `python -I verifier/compare.py` on the two JSON reports: `raw differing values: 2`: `$.generated_at`, `$.generated_by.version: 0.23.1 -> 0.23.2`. Trace JSON and report schema: 0 differences. Markdown report: the `Generated:` line only. Log `verifier/evidence/c3-compare-py312.log`.
- Same result with both versions under uvx's default Python 3.15: `verifier/evidence/c3-compare-same-env.log`.
- The Driver's kept pair (`scratch/report-0.23.1`, `scratch/report-0.23.2`) compares the same way: 2 differing values in the report, 0 in the trace.
- Not a difference between the versions: across Python 3.15 (0.23.1) and 3.12 (0.23.2) the file lists of the report and trace come out in another order, with equal content once sorted (`verifier/evidence/c3-compare.log`). The order disappears as a difference when both versions run on one Python.

C4 verified at b66873f328de42d250856a3bdefe06f3305223eb: the CI job `viewer-graph` passes with 0.23.2.

- `gh pr checks 928`: `viewer-graph pass 7m13s` (run 53130106736, job 164524450433, check run head b66873f).
- Job log (merge of b66873f into e1b587186): `+ okf-schema==0.23.2`; `okfreq generate-report requirements --html-chunks ... --require-diagrams`; `tests 61`, `pass 61`, `fail 0`, `skipped 0`; `ci-viewer-graph: passed`. Log `scratch/verifier/ci/viewer-graph.log`.

C5 verified at b66873f328de42d250856a3bdefe06f3305223eb: `just check` passed once on the rebased head, and the PR's CI is green at that commit, visual jobs included.

- Driver's note (`chantier log CR-760`, proof here as the rule's exception): `2027-01-01T11:10:02Z before first push at b66873f: just check: pass`. Log `gates/just-check.log`, first line `check: format passed (0.5 s)`, ends `check: passed`, `rc=0`, written 11:09:47Z, after the commit (10:50:35Z). Not run again.
- `chantier handoff CR-760`: no long gate in `chantier.yaml`; head b66873f.
- `gh pr checks 928` exit 0 and `gh api .../commits/b66873f.../check-runs`: success for `checks`, `report`, `static`, `static-unit`, `static-windows`, `static-windows-unit`, `security`, `embed`, `viewer-graph`, `visual-scope`, `visual`, `visual-2`, `visual-3`, `visual-4`, `equality (1)` to `equality (4)`; no failure or pending. Skipped, as on any pull request: `integration`, `acceptance`, `perf`, `stress`, `toc-loop`, `release-check`, `release`, `tag-release`, `pages`, `gallery`.
- `visual-scope` log: `2 of 2 changed paths are read by the visual stage`, `visual=true equality=true`.
- `static` log: `+ okf-schema==0.23.2`, `check: requirements-lint passed (116.9 s)`, `ci-static: passed`.

## Images and background tasks

No image captured and none in the evidence of this CR. No background task started.
