# CR-718 verification: VERIFIED

Head: 4063424a662903a9947dccab51dbe10d46ef791c

open: none. C1 to C5 proven at this head; CI run 52254510700 is complete (18 pass, 10 skipping, 0 fail).
Base: origin/main 1b846272 is the merge base and the remote main (git ls-remote).
Visual change: none, no image captured or judged. PR description: not judged in this pass.

## Claims

All judged at 4063424a662903a9947dccab51dbe10d46ef791c, in the CR's worktree, clean tree. Raw logs: `work/scratch/verifier-*.log`.

Checks run here: `requirements-lint`, `okfreq validate` and `requirements-chunks` only, under the one exception (the CR changes the version that does these checks). No test suite, `just check` or gate run; chantier.yaml names no long gate.

C1: proven. okf-schema 0.22.0 installed, and the lock moves okf-schema only.

- `uv pip show okf-schema` in the worktree (already set up, `just dev` not run again): `Version: 0.22.0`.
- CI from the lock: `+ okf-schema==0.22.0` in the logs of `viewer-graph` and `static-unit`.
- `git diff origin/main...HEAD -- uv.lock`: the `okf-schema` package entry (version, sdist, wheel) and its specifier `>=0.21.0` to `>=0.22.0`; no other package or dependency line.

C2: proven. Lint passes and there is no W006.

- `just requirements-lint`: exit 0; `753 requirements, 0 errors, 44 warnings`; `0 files would change`; `use case diagrams: 108 StRS checked, all parse`.
- `uv run --no-sync --group requirements okfreq validate requirements --check-links --project-root .`: exit 0, 0 lines with `W006`.
- Control, same command and version on the base 1b846272 (`git archive` into scratch): `46 warnings`, two `W006`, DIAG-047 and PREVIEW-072. So the check is active and the markers remove exactly those two.

C3: proven. The two test files pass, and their diff is the four marker lines.

- `git diff origin/main...HEAD -- test/`: 4 added comment lines, 0 removed. `DIAG-047#S1` above `a second render of the same source starts no process`; `PREVIEW-072#S1` above both `P3:` tests; `PREVIEW-072#S2` above `P4:`.
- Pass: CI `static-unit` at this head, `check: unit passed (260.0 s)`; `static-windows-unit` pass. `test:unit` runs `out/test/{core,page,...}/**/*.test.js`, which holds both files. A passing log does not name single tests; the files were not run alone.

C4: proven. Chunks build with the diagrams drawn, and `viewer-graph` is green.

- `just requirements-chunks`: exit 0, `Generated: out\requirements-chunks\manifest.json` (`"version": "0.22.0"`).
- In the 765 HTML chunks: 108 pages hold a drawn Mermaid SVG (108 SVG, one per StRS), 0 undrawn Mermaid blocks.
- `gh pr checks 856`: `viewer-graph pass`; its log: `ci-viewer-graph: passed`.

C5: proven. `just check` passed once, and CI is green at this commit.

- `work/just-check.log`: first line `check: format passed (9.2 s)`, last `check: passed`, `unit` and `requirements-lint` passed. Written 08:12 UTC, after the commit (07:35 UTC); the log itself names no SHA, the Driver's note does: `before first push at 4063424: just check: pass`. Not run again.
- `gh pr view 856 --json headRefOid`: 4063424a. `gh pr checks 856`: pass: checks, static, static-unit, static-windows, static-windows-unit, security, embed, viewer-graph, visual-scope, visual, visual-2, visual-3, visual-4, equality (1 to 4), report. Skipping (not counted as green): acceptance, gallery, integration, pages, perf, release, release-check, stress, tag-release, toc-loop.

## Scope (specification sections 3 and 4)

The 8 files of `git diff --stat origin/main...HEAD` are those of section 3: `pyproject.toml`, `uv.lock`, `CONTRIBUTING.md` ("okf-schema 0.22"), the two test files, the two requirements (`tested_in_files` only, statements unchanged) and `requirements/tiers/log.md` (dated 2026-12-28, names both). No CHANGELOG line, nothing under `src/`, `.agents/` or `requirements/guidelines/`.

The PR was still a draft when read: the Driver's step, not a claim.
