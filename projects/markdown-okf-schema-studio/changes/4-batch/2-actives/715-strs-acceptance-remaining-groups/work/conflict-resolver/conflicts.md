# CR-715 rebase onto 980b9446 (CR-731)
result: rebase by the stack driver (--onto 980b9446 191779a8), no conflict, 2f0f9467; one spacing fix, amended to a006c7077b2d9db637727128ce61da7e117031d2; not pushed
fast gate: the rules name none; `just check` not run (low memory). Narrow checks, on the fixed tree before the amend:
- `python scripts/requirements_log.py --check requirements/tiers/log.md`: passed
- `just check-limits`: passed (2212 files, 0 on the size baseline)
- `just requirements-lint`: exit 0 (108 use cases, 184 paths, 0 waived, 3374 scenarios tested)
- `pytest -q test/build/test_check_scenario_coverage.py`: 28 passed
open: none

## requirements/tiers/log.md, `## 2026-12-29`
Auto-merge left no blank line before CR-715's `###` heading. Added one; CR-731's and CR-715's entries are both kept.

## Notes
- The amend was asked by the stack driver's prompt; the role card says never commit.
- Not changed (outside the asked fix): CR-715's log entry ends its figures with "The check counts 3366 tested scenarios"; on this base the check counts 3374.
- requirements-lint prints warnings that do not fail it, among them title-length on SwRS-MDOKFSTUDIO-EDIT-139 and EDIT-140.
