# CR-126 conflicts
rebase: done, 8b422fb -> de93a04 on base d9831ec (`rebase --onto d9831ec 6740cb9`), tree clean, not pushed
fast gate: the rules name none
checks: `uv run --python 3.12 --frozen -- okfreq lint requirements --check --check-links --project-root .` exit 0
checks: `uv run --python 3.12 --frozen -- okfreq update-coverage requirements --check` exit 0
checks: `uv run --python 3.12 --frozen -- pytest -n 4 -q tests/test_okfreq.py tests/test_skill_resources.py`: 180 passed; exit status not read, the run prints the 95% coverage threshold as not reached (48.91%, two files only)
guideline copies: both differ from the shipped one only by its `@implements_req` marker line and the blank after it, as at the base
long gate: not run
open: none

## requirements/tiers/log.md, under `## 2026-12-26` (one hunk)
- base side: "A link that leaves tiers/ is refused by every okfreq command that loads the requirements" (CR-123).
- CR side: "Form of a requirement, scopes and standards in the shared guideline" (CR-126).
- Choice: both kept whole under the single heading, base entry first, then the CR's, separated by a blank line. No BOM before or after.
