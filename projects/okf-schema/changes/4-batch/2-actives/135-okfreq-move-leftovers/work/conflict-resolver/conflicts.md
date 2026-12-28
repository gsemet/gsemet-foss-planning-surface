# CR-135 rebase onto origin/main (6b640df)
result: done, not pushed. 41eab82 -> 083969f99fc4fe3d604b6a9e99497f30cf5ade1c (commits a836411, 083969f); worktree clean
fast gate: the rules name none
checked: `okfreq lint requirements --check --check-links --project-root .` and `okfreq update-coverage requirements --check`: no change
checked: pytest on the test_okfreq*, test_okf03_breaks, test_okf03_lint_output, test_docs_okfreq_report, test_acceptance_okfreq, test_tutorial_okfreq, test_project_contract, test_requirement_indexes, test_public_specs, test_release_notes files (3 runs, `--python 3.12`): 1716 passed, 9 skipped, 0 failed
note: the first run (cli, move, purge, okf03) exited 1 only on coverage, 63.60% < 95% on a subset; the long gate was not run
open: none

## requirements/tiers/log.md (commit 1)
Both sides added an entry at the top of `## 2026-12-27`. Kept both, whole: CR-135's first (newest), then CR-134's "Warn about four breaks of OKF 0.3".

## CHANGELOG.md (commit 2, applied without a conflict, result wrong)
Both commits had added their entry plus a `## v0.22.0 (2026-12-27)` heading. The clean apply left that heading twice and put CR-134's `validate` entry under the first one, as released.
Choice: `Unreleased` holds `### Feat` (CR-134) then `### Fix` (CR-135), followed by one `## v0.22.0` heading. Done by reopening the commit (`rebase -i a836411`, `edit`), staging the file and `rebase --continue`; message and author date unchanged.

## Checked for a silent clash
CR-135 tells a warning by `^W\d+ `; CR-134's `W25`, `W26`, `W28` reach okfreq as `W25 <path>: ...`, so they stay warnings. The other shared files merged without a conflict.
