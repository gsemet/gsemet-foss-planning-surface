# CR-110 restack on CR-108 (004bc85)

- 539bf7b, docs/source/explanation/project-feature-coverage.md: both sides added a table row at the same spot. Kept both: CR-108 spec row, then CR-110 init/new row.
- 776896a, same file: rewording of the CR-110 init/new row (stderr only). Kept CR-108 spec row plus the newer 776896a wording; dropped the older 539bf7b wording of that row.

Result head: 8fe8ff3 (c5916d9, 8fe8ff3 on 004bc85). No merge commit.

Fast gate: `uv run -- pytest tests/test_cli_core.py tests/test_integration.py tests/test_public_specs.py -q` -> 305 passed, 1 failed (coverage threshold 95% not met, expected for a subset):
FAILED tests/test_public_specs.py::test_every_known_gap_is_still_real[schema-init-timestamp]
Cause: CR-108's spec documents "init writes timestamp" as a known gap; CR-110 fixes it, so the gap is no longer real. Not a text conflict; needs a product decision/edit (update docs/spec and the test's gap list). Not touched.
