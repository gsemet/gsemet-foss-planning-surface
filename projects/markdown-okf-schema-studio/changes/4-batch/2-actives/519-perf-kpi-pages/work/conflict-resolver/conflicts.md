# CR-519: rebase onto CR-557 (40c9f4a7)

Result: both commits rebased, tree clean, no merge commit, nothing pushed.

- 4802ee72 -> c31f42f0 (feat: show the performance KPI scores on the published site)
- a9e8cd65 -> 1c7e5f37 (feat: refuse a performance report that lists a KPI twice): no conflict, `git range-diff` shows it identical

Intents: the base runs the integration job in three parts; this CR adds the `perf` job and its `e2e-perf` artifact. Every hunk keeps both. No product question came up.

## Conflicted hunks (first commit)

| File, hunk | Choice |
| --- | --- |
| `.github/workflows/pages.yml`, comment on the merged reports artifact | three integration parts (base) plus the perf stage (CR) |
| `justfile`, `release-tests` file list | base list (with `test_requirements_log.py`, `test_check_requirement_ids.py`) plus `test_perf_reports.py` after `test_perf_workflows.py` |
| `justfile`, comment of `ci-report` | the CR's perf stage sentence, with "three parts" (base) |
| `scripts/select_e2e_run.py`, module docstring | three parts and the refused two-part run (base), plus `e2e-perf` and the `perf` job (CR) |
| `scripts/select_e2e_run.py`, comment above `REQUIRED_JOBS` | rewritten as one: integration three legs, stress two, bare jobs before the first split, `perf` one job without legs |
| `test_select_e2e_run.py`, `LEGS` / `GOOD_JOBS` | three integration legs plus `perf` in the good jobs |
| `test_select_e2e_run.py`, rejected-jobs parameters | the `integration (3)` cases and the three `perf` cases |
| `test_select_e2e_run.py`, `ATTEMPT_1` | three integration artifacts plus `e2e-perf-attempt-1` |
| `test_select_e2e_run.py`, artifacts without attempt suffix | three parts plus `e2e-perf` |
| `test_select_e2e_run.py`, problem message names each leg | the three-leg assertion plus the CR's assertion that `perf` is outside the bare jobs |
| `SwRS-MDOKFSTUDIO-CORE-076`, S6 table | base rows with `integration (3)` and the two-part refusal row; `perf` added to the yes/no rows; the CR's rows "run made before the `perf` job" and "no live `e2e-perf` artifact"; `e2e-integration-3` and `e2e-perf` both in the stale-report row; the before-the-parts row also requires `perf` and `e2e-perf` |
| `SwRS-MDOKFSTUDIO-CORE-076`, verification notes | base paragraph (three legs) plus the CR's two additions: the `perf` job and artifact in the selection tests, and `test_perf_reports.py` |

## Requirements log and ids under the new base rules

- Read `requirements/guidelines/project.guidelines.md` ("Log headings"), `.gitattributes` and the two new scripts at the base.
- Nothing had to change for those rules. The log merged by `merge=union` without a conflict; `just requirements-update` reported `requirements-log: unchanged` and changed no file. The CR-519 entry (both commits) and the base's CR-550 entry are both present, no line kept twice; `just requirements-lint` passes.
- Ids: the only new one is `SwRS-MDOKFSTUDIO-CORE-100`. After `git fetch origin`, among `origin/main`, `origin/chantier/*` and local branches, only this CR's own branch (local and remote) holds that file. No renumbering.

## For the steering session: `requirements-ids-check` fails until the push

`just requirements-ids-check` (base origin/main, and base origin/chantier/batch-12/cr-557-...) FAILS here:

    check-requirement-ids: SwRS-MDOKFSTUDIO-CORE-100 is also added by origin/chantier/batch-12/cr-519-the-site-shows-the-performance-kpi-score (4802ee72); renumber one side with okfreq new and follow its markers

This is the CR's own pre-rebase remote head (a9e8cd65): the conflict resolution changed the patch of 4802ee72, so `--cherry-pick` no longer sees a copy. Do not renumber. It should pass once the branch is pushed with `--force-with-lease`, because the remote ref is then in HEAD's history (not run: no push here).

Consequence: `just ci-static`, so `just preflight`, runs this check and will fail on it before the push. It comes from the check CR-557 adds (`scripts/check_requirement_ids.py`), which flags any rebased branch that had a conflict in a commit adding a requirement, until that branch is pushed: a possible finding for CR-557.

## Gates

- `just requirements-update`: exit 0, no file changed.
- `just requirements-lint`: passed (1258 requirements, 0 errors, 41 warnings).
- `just check-no-merge-commits origin/chantier/batch-12/cr-557-no-merge-conflict-on-the-requirements-lo`: passed (2 commits).
- Fast gate `just check` at 1c7e5f37: passed (exit 0, all 15 steps, 206.7 s; log: `check.log` beside this file).
- Not run: `just preflight`, `just security-scan`. The known detect-secrets finding at `test/site/perfPage.test.ts:32` is left for the next round, as instructed.
