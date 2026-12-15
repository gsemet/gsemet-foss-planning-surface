# Verify CR-111

Head: 272e3a0886aba25a7b5b6da0acff6f0f3736235b
Base (CR-110 branch): 776896a. Worktree clean (`git status --short` empty) at every command below. All claims judged at 272e3a0.

## Claims

1. pyproject and CI matrix (272e3a0). `git show 272e3a0:pyproject.toml | grep ...`: `requires-python = ">=3.12"`; classifiers only `Python :: 3`, `3.12`, `3.13`; `target-version = "py312"`; `python_version = "3.12"`. `git show 272e3a0:.github/workflows/ci.yml`: `python-version: ["3.12", "3.13"]` (line 15); the other job pins "3.12". PASS.
2. Leftover old versions (272e3a0). `git grep -nE "3\.1[01]([^0-9]|$)|py31[01]" 272e3a0 -- . ':!uv.lock' ':!CHANGELOG.md' ':!.github/changes'` printed exactly two lines: `.github/guidelines/python-module-documentation.guidelines.md:46` ("Python 3.10+ typing", kept by Q5) and `docs/source/installation.md:5` (new 0.19.0 text). `git diff --stat 776896a 272e3a0 -- .github/guidelines guidelines.lock.json` printed nothing. PASS.
3. Lock (272e3a0). `uv lock --check`: "Resolved 75 packages", exit 0. uv.lock line 3 `requires-python = ">=3.12"`. One `soupsieve` 4.1.5 (>=4.0.0), one `urllib3` 2.8.1 (>=2.8.0). Name/version pair set diff 776896a vs 272e3a0 (awk over `[[package]]`): new = soupsieve 4.1.5, urllib3 2.8.1 only. Removed = docutils 0.21.2, exceptiongroup 1.3.1, markdown-it-py 3.0.0, myst-parser 4.0.1, rpds-py 0.30.0, soupsieve 2.8.4, sphinx 8.1.3 and 9.0.4, sphinx-autodoc-typehints 3.0.1 and 3.6.1, sphinx-design 0.6.1, tomli 2.4.1, urllib3 2.7.0 (pre-3.12 forks). PASS.
4. `just style-check` on the clean worktree at 272e3a0: "74 files already formatted", "All checks passed!". Preflight: not rerun, cited. Gate log work/gates/20261215-193547.log, first line `gate CR-111 branch chantier/batch-02/cr-111-... head 272e3a0886aba25a7b5b6da0acff6f0f3736235b`, `$ just preflight`, last line `result: pass at 272e3a0886aba25a7b5b6da0acff6f0f3736235b` (also shown by `$CHANTIER handoff CR-111`: long gate passed). Extra: `pytest -k fraction` 2 passed (the cases covering the removed workaround). PASS.
5. `uv build --wheel` built okf_schema-0.19.0-py3-none-any.whl. METADATA: `Requires-Python: >=3.12`, classifiers `Python :: 3`, `3.12`, `3.13`; none for 3.10 or 3.11. PASS.
6. Install. Python 3.12.10 venv: `uv pip install <wheel>` ok, `okf-schema --version` -> `okf-schema, version 0.19.0`. Python 3.11.18 venv: `uv pip install <wheel>` -> `error: No solution found ... Because the current Python version (3.11.18) does not satisfy Python>=3.12 and okf-schema==0.19.0 depends on Python>=3.12 ...`, exit 1. PASS. (Wheel version string is 0.19.0 because the version is not bumped; irrelevant.)
7. `uv run cz changelog --dry-run --incremental` at 272e3a0: `## Unreleased` / `### BREAKING CHANGE` lists "Python 3.10 and 3.11 are no longer supported; Python 3.12 or later is required." with the migration text. PASS.
8. CI: UNVERIFIED. PR 83 is a draft on the CR-110 branch base; `statusCheckRollup` is empty (0 checks). Ubuntu, macOS and Python 3.13 are therefore unproven locally (this run: Windows, Python 3.12). Not proven by CI.
9. Post-merge Dependabot alerts: not a hand-back check, not run.

## PR description (pr-body.md vs posted vs diff at 272e3a0)

- Posted body equals work/pr-body.md (same text). Renders (headings, lists, table, details fold). No images.
- Claims vs diff: pyproject/ruff/mypy, classifiers, ci matrix, uv.lock refresh with only the two new pairs (above), `timezone.utc` -> `UTC` and `_FRACTION_RE` workaround removal in validator.py (diff shows both), docs (installation, README, tutorials, how-to, AGENTS.md, CONTRIBUTING.md) and four skill files (okf-schema, okfkb, okfreq, okfreq-setup table row) all match the 22-file diff. Known gaps match (guideline line 46 untouched, CHANGELOG.md not in diff). Alerts line states expected numbers, not claimed closed.
- Checked boxes have proof (tests: diff shows no behavior change, fraction cases pass; docs updated).
- No Review box. No `issue:` line required.
- Wording faults (not blocking):
  - Wording: Checklist: "- [ ] I have run `just preflight` and all checks pass" -> "- [x] I have run `just preflight` and all checks pass" (gate log 20261215-193547.log passed at 272e3a0)
  - Wording: Related Issues: "## Related Issues\n\nNone." -> "" (empty "None" section removed)

CI is UNVERIFIED for the forge (no checks run on the draft with this base); all other evidence-plan checks 1 to 7 pass, and the spec's hold on CI is the Driver's to settle after the base moves. Background tasks started: none.

## Short pass: posted PR description at 272e3a0 (judged 272e3a0, no check re-run)

Command: `gh pr view 83 --repo gsemet/okf-schema --json body,headRefOid` -> headRefOid 272e3a0886aba25a7b5b6da0acff6f0f3736235b (= worktree HEAD).
- Claims true against the full pass above (VERIFIED at 272e3a0, claims 1-7): requires-python/classifiers/ruff/mypy, CI matrix, lock refresh (only soupsieve 4.1.5, urllib3 2.8.1 new), UTC and fraction workaround, docs/skills surfaces, 0.19.0 text.
- Preflight box ticked: proof is gate log 20261215-193547.log, `result: pass at 272e3a0886aba25a7b5b6da0acff6f0f3736235b`, same head. Tests box states fraction cases cover the workaround (claim 4).
- Known gaps hold the unproven claim: the CI bullet is marked **UNVERIFIED** (claim 8); guideline line 46 and CHANGELOG.md bullets match claim 2 and the diff.
- Alert numbers are stated as expected (spec line 245), not claimed closed.
- Template sections Description, Type of Change, Checklist all present; Related Issues removed as empty (no fault). Extra sections Alerts, Product surfaces, Known gaps, fold are fine. No Review box, no images, no STALE mark.
- Wording: 0 (the two earlier wording items are applied in the posted body).
Background tasks started: none.

VERIFIED
