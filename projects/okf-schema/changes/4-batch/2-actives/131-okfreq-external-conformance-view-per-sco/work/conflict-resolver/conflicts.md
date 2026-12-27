# CR-131 restack onto CR-125 (8a57c23)

Rebase: done, old head f49f4bd, new head 6b8e5c35333773d4bfe2f69d04eafd062a076f04 (2 commits).
NOT COMMITTED, for the Driver: `requirements/tiers/swrs/okfreq/SwRS-OKFSCHEMA-OKFREQ-005.md` is staged
(one generated line, `tests/test_project_contract.py` in `tested_in_files`). Without it,
`just requirements-lint` fails at 6b8e5c3: `1 files would change`.
Gate, with the staged line, `UV_PYTHON=3.12`: pass. `just style-check`, `lint`, `requirements-lint`,
`release-notes-check`, `typecheck`, `test` (2638 passed, 16 skipped), `refresh-requirements-guideline`,
`refresh-all-examples` (no content drift), `requirements-report`, and `sphinx-build -W` as in `just docs`.
Not run: `just style` (style-check instead), `just changelog`.
open: none

## Cause of the staged line

CR-127 (base) added a test marked `OKFREQ-005#S7` in `tests/test_project_contract.py`; CR-131 adds that
file to the `okfreq` scope's `test_dirs`. Only the two together make the generated field stale.

## Commit 1 (19ea612, now 61d17c3): both sides kept in every hunk

- `docs/source/reference/okfreq-cli.md`: `validate` row has the `follows`/`known_deviation`/`W008` sentence
  before the `W006` sentence; `lint` row lists `W005`, `W006`, `W008` and keeps the `missing_markers` text.
- `examples/okfreq-examples/README.md`: bullets in the showcase's order (known_deviation, missing ID,
  missing marker, trace_compare).
- `requirements/guidelines/project.guidelines.md`: both bullets (`missing_markers`, `core` follows OKF).
- `StRS-OKFSCHEMA-OKFREQ-001.md` (`derived_by` and Links) and `swrs/okfreq/index.md`: 021 then 023.
- `src/okf_schema/okfreq/cli.py`: both sentences under one `versionchanged:: 0.22.0` of `lint`.
- `tests/test_examples.py`: outcome count 17 (base had 14, two added by the base, one by CR-131), three asserts.
- `tests/test_project_contract.py`: both new tests.
- `tests/test_skill_resources.py`: CR-131's `Studio` assert and parametrized test, then the base's
  gardening audit test, each with its own import and install lines.

## Commit 2 (f49f4bd, now 6b8e5c3)

- `CHANGELOG.md`, Unreleased/Feat: CR-131's line first, then the base's two.

## Logs

`work/gates/restack-test.log`, `restack-generated.log`, `restack-docs.log`.
