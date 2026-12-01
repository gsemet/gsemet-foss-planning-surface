# Coder evidence, round 1 (CR-533)

Worktree: `<worktree>` (branch chantier/batch-11/cr-533-..., base origin/main 0e7bcf5f). Paths shown as `<worktree>`.
Raw outputs are in the files named below (same folder).

## 1. Diff of the pins (`1-diff-pyproject-uvlock.txt`)

`git diff --stat origin/main -- pyproject.toml uv.lock`: pyproject.toml 1 line, uv.lock 8 lines (4 + 4), 5 insertions, 5 deletions.
uv.lock changed only: the `requires-dev` specifier (`>=0.19.0`), the okf-schema `version` (0.19.0), its sdist
URL/hash/size/upload-time and its wheel URL/hash/size/upload-time. No other package moved. The lock was re-locked
by `just dev` (second run, after the `pyproject.toml` edit): it reported `Resolved 59 packages`, `- okf-schema==0.18.1`, `+ okf-schema==0.19.0`.

## 2. Installed version

`uv run --no-sync --group requirements python -c "import importlib.metadata as m; print(m.version('okf-schema'))"` printed `0.19.0`.

## 3. `just requirements-lint` (`3-just-requirements-lint.txt`, `3-log-md-diff.txt`)

Exit 0. `okfreq validate requirements --check-links --project-root .`: `1231 requirements, 0 errors, 35 warnings`
(the same count with the new log entry in place: it quotes no Markdown link example, so it adds no W2).
Then `okfreq lint --check --check-links`: 0 indexes / 0 projections would change; `update-coverage --check`: 0 files would change;
`check_main_paths.py`: 96 StRS checked, 625 SwRS citations, all valid; `check:diagrams`: 94 StRS checked, all parse.

The 35 W2 split by file: `log.md` 3 (path, path, url), `palette-slash/index.md` 6 (path, path, url, name, url, url),
and 26 in SwRS bodies (BLOCK-069 1, GFM-016 1, GFM-018 1, PALETTE-004 5, -039 1, -092 3, -109 5, -153 1, -203 1, -217 2, -264 5).
New compared with 0.18.1 (26 W2 on SwRS bodies): the 9 in `log.md` (2 path, 1 url) and `palette-slash/index.md`
(2 path, 3 url, 1 name), exactly the list of the spec. No other W2, no other finding.

## 4. `just requirements-update` (`4-just-requirements-update.txt`)

Exit 0 (`0 indexes updated`, `0 requirement OKF projections updated`). `git status --short requirements/`:

```
 M requirements/tiers/log.md
```

## 5. `just requirements-report` (`5-just-requirements-report.txt`, `5-okfreq-status-requirements.txt`)

Exit 0. `out/reports/requirements/requirements-report.json`: `generated_by` = tool okfreq, version `0.19.0`, command `okfreq generate-report`.
`okfreq status requirements` (also saved): 1231 requirements; lifecycle proposed 544, approved 15, deprecated 66, superseded 606; errors 0.
Not compared with origin/main (the Driver does it).

## Fast gate: `just check` (`5-just-check-summary.txt`)

Exit 0. Highlights: boundaries passed (414 modules), limits passed, exports clean, markers ok, settings passed,
clip-kit 56/56, unit 5589 tests / 0 fail, security 116/116, build pytest 298 passed, release-notes ok,
requirements validate 1231 requirements, 0 errors, 35 warnings. `just preflight` not run (the Driver runs it).

## Final state

`git status --short` in the worktree: ` M pyproject.toml`, ` M requirements/tiers/log.md`, ` M uv.lock`. Nothing staged or committed.
`out/` is untracked and ignored.
