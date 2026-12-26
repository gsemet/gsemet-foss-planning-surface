# CR-125 rebase of 0e80125 onto 661a085 (CR-127)
result: done, two commits af531b5dd50014735f850e54fdc8462365a4d06d and cedae78cc5ab2f11fab78535acd5b8ebc4050948, tree clean; not pushed
gate: rules name no fast gate; ran preflight's checks, each as `uv run --python 3.12 -- <cmd>`, all passed
gate cmds: ruff format --check, ruff check, okfreq lint requirements --check --check-links --project-root ., okfreq update-coverage requirements --check
gate cmds: python scripts/release_notes.py --check, ty check, mypy, pytest -n auto (2596 passed, 16 skipped, coverage 96.35%)
not run: `just preflight` itself (no style write, `just changelog`, guideline refresh, example refresh, report)
changed beyond the conflicts: showcase outcome count 15 -> 16 in tests/test_examples.py (auto-merged, was wrong)
open: none

Only commit 1 (9409eb2 -> af531b5) conflicted; commit 2 applied unchanged (range-diff `=`).

## 1. examples/okfreq-examples/showcase.py, end of run_showcase

- Base: the `missing_markers` scenario. CR-125: the `trace_compare` scenario. Both shared one closing `)`.
- Choice: both kept whole, base first, each `outcomes[...]` closed. Each uses its own temporary project.

## 2. examples/okfreq-examples/README.md, list of what the showcase verifies

- Choice: both bullets kept, base first; its final `.` became `;`.
- "in a second temporary project" became "in another temporary project": the base already adds one.

## 3. tests/test_examples.py

- Markers: `SwRS-OKFSCHEMA-OKFREQ-005#S7` (base) and `-021#S1` (CR-125), both kept.
- Assertions: `"missing_markers"` and `"trace_compare"`, both kept.
- Beside the hunk: each side had moved `len(outcomes)` from 14 to 15, so git merged it silently. Now 16.

## 4. requirements/tiers/log.md, under `## 2026-12-26`

- Choice: both entries kept whole under the one date heading, CR-125 first (newest first).

## Checked, unchanged

- Identifiers: CR-127 adds no requirement, only scenarios in -005 and -008; -021 and -003 S4 do not collide.
- `core.py`, `cli.py` merged by git: `marker_counts` stays the last key of `trace --json`, and it uses the
  scan CR-127 changed (folders outside the project are left out of both).
- Generated requirement fields and indexes: 0 would change; `okfreq validate`: 42 requirements, 0 errors,
  0 warnings, with this repository's `missing_markers: error`.
- Auto-merged docs and skills: the list of commands that load no requirements still names `trace-compare`.
- Gate log: `work/gates/rebase-661a085-pytest.log`.
