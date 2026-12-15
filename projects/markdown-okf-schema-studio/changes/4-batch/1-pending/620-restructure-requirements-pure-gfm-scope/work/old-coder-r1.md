# CR-101 round 1: coder notes

## Gates (worktree batch-01-CR-101, nothing committed)

- `uv run --no-sync --group requirements python scripts/requirements_renumber.py --check out/reports/requirements/base-trace.json out/reports/requirements/head-trace.json requirements/id-mapping-2026-12.csv`: pass (31 hand changes matched).
- `just check`: pass (all 17 steps, including requirements-lint, release-tests with the two new pytest files, unit with the site tests, check-markers).
- `just requirements-update`: pass.
- Not run: `just preflight`, CI-only jobs, `just ci-viewer-graph`, visual/e2e.

## Spec items

- Renumbering script, test, mapping CSV and MD, run applied: done (670 requirement files, 6 splits, 16 approved StRS keep approval, `approved_at 2026-12-15T12:00:00+01:00`).
- config.yml 13 scopes, constitution exception, project guidelines (scopes, wording, examples), glossary, AGENTS.md, CONTRIBUTING.md, how-we-test: done.
- Log entry `requirements/tiers/log.md`: done in shape; open: it does not yet list the hand changes and rendering-core moves item by item (they are in the mapping MD).
- Wording check script and test, wired into `requirements-lint` and release-tests: done (advisory warnings, 681 on existing texts; rewriting them is out of scope).
- Site scope map (`scopes.ts`, model, cards, home and their tests): done.
- Six split texts (titles, descriptions, normative): done. Open: Verification notes of the split parts are not divided.
- Markers/citations of split ids: hand markers set for GFM-015/MDEXT-001/MDEXT-002/MDEXT-003/EDIT-001/PREVIEW-015/MYST-002; open: the 53 split-nofragment and 18 split-multi citations default to the first part (listed in the mapping MD), to be reviewed.
- Build tests naming e2e groups as scopes: open, not reviewed; they pass.

## Decisions to review

- SwRS-CORE-090 moved to delivery (beyond the spec list); six rendering-core requirements moved to gfm (CORE-077 borderline); no table-editing requirement moved.
- Retired ids cited in code (StRS-MYST-001, SwRS-BLOCK-258, SwRS-BLOCK-012) replaced by hand (`HAND_RETIRED`).
- Five invented ids in test fixtures/prose (GFM-102, DIAG-900/901/999, GFM-14) left untouched.
- The renumber script wrote CRLF on Windows; files were normalised to LF afterwards (`work/scratch/fixeol.py`).
- Hand changes section of the mapping MD was generated from the check output, then completed by hand.
