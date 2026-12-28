# CR-718 verification: VERIFIED (delta pass after restacks)

Head: 1fd0f6949cf8c88b91a1503501852716a02dd360

open: none. C1 to C5 proven at this head; every CI job that ran at this head passed.
Base: 7ec2700a (merge base, and the remote head of the PR's base branch). Previous pass: 4063424 on 1b84627.
The CR's diff is now 4 files: its test markers and `tested_in_files` lines already come with the base (see C3).
Visual change: none, no image captured. PR description: not judged (see the last section).

## Claims

Judged at 1fd0f6949cf8c88b91a1503501852716a02dd360, clean tree, pushed head = PR head (`git ls-remote`, `gh pr view 856`). Raw logs: `work/scratch/verifier-*-1fd0f69.log`.

Move: `git range-diff 1b846272..4063424a 7ec2700a..1fd0f694` shows that the commit lost its hunks under `test/` and under the two requirement files, and that `log.md` changed context. Checks run here: `requirements-lint` and `okfreq validate` only (the CR changes the version that does them). No test suite, `just check` or gate.

C1: proven. okf-schema 0.22.0 installed, and the lock moves okf-schema only.

- `uv pip show okf-schema` in the worktree: `Version: 0.22.0`.
- `git diff 7ec2700a 1fd0f694 -- uv.lock`: the `okf-schema` package entry (version, sdist, wheel) and its specifier `>=0.21.0` to `>=0.22.0`; no other package or dependency line.
- CI from the lock: `+ okf-schema==0.22.0` in the logs of `static-unit` and `viewer-graph`.

C2: proven. Lint passes and there is no W006, with the base's new requirements too.

- `just requirements-lint`: exit 0; `753 requirements, 0 errors, 44 warnings`; `0 files would change`; `use case diagrams: 108 StRS checked, all parse`.
- `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`: exit 0.
- Lines with `W006` in both logs: 0.
- Control, carried from 4063424: at 1b84627 the same version gave two `W006` (DIAG-047, PREVIEW-072), so the check is active.

C3: proven. The markers are at the places the specification names, and the two test files pass. The CR's own diff now touches no test file, so it holds no line other than markers.

- `git grep "@tests_req SwRS-MDOKFSTUDIO-(DIAG-047|PREVIEW-072)" HEAD -- test/`: `DIAG-047#S1` above `a second render of the same source starts no process`; `PREVIEW-072#S1` above both `P3:` tests; `PREVIEW-072#S2` above `P4:`.
- `git log -S"@tests_req SwRS-MDOKFSTUDIO-<id>" 1b846272..HEAD -- test/`: they arrive with the base, DIAG-047 from da24a4a8 and PREVIEW-072 from 67ff9070.
- `tested_in_files` of the two requirements names the two test files at HEAD.
- Pass: CI `static-unit` at this head, `check: unit passed (315.0 s)`; `static-windows-unit` pass. A passing log does not name single tests; the files were not run alone.

C4: proven. Chunks build with the diagrams drawn, and `viewer-graph` is green.

- Log of the CI job `viewer-graph` at this head: `okfreq generate-report requirements --html-chunks out/requirements-chunks --folder-links --require-diagrams`, `Generated: out/requirements-chunks/manifest.json`, `ci-viewer-graph: passed`.
- A local `just requirements-chunks` was started, then stopped unfinished as redundant with that job; it proves nothing.

C5: proven. CI is green at this commit, and `just check` passed before the first push.

- `gh pr checks 856` at 1fd0f694: pass: checks, static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, visual-scope, visual, visual-2, visual-3, visual-4, equality (1 to 4), report. Skipping (not counted as green): acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop.
- `just check`, carried from 4063424: the Driver's note `before first push at 4063424: just check: pass`. Not run again.

## Scope (specification sections 3 and 4)

`git diff --stat 7ec2700a 1fd0f694`: `CONTRIBUTING.md` ("okf-schema 0.22"), `pyproject.toml`, `uv.lock`, `requirements/tiers/log.md` (entry under 2026-12-28 naming both requirements; true at HEAD). No CHANGELOG line, nothing under `src/`, `.agents/` or `requirements/guidelines/`.

## Not judged: the posted PR description

A full pass does not judge it, and it does not change this verdict. It was posted at 4063424, before the move: it says that this PR's tests now carry the markers, which its diff no longer does (they come with the base branch), and its Test plan names 4063424 for the gates, the review and CI. To redo before the PR is ready.
