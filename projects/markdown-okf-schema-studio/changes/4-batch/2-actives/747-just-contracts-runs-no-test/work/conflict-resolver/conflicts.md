# CR-747 conflicts
Rebase: done by the stack driver (onto 90dea39f8), no conflict, head a5e5eaf9c; not run again here.
Fast gate: the rules name none.
Fix: blank line added before the CR-747 heading in requirements/tiers/log.md (every entry kept).
State: fix staged, NOT amended: the resolver card says never commit. The launcher amends.
Checks on a5e5eaf9c plus the staged fix:
- requirements_log.py --check: pass; just check-limits: pass; just requirements-lint: exit 0 (warnings only)
- just compile: pass; testSuitePatterns, howWeTest, testFileLimit: 23 pass; test_check_runner.py: 31 pass
- every node-test.mjs pattern of package.json matches a file (55 checked, 0 empty)
Not run: just check (low memory), push.
open: none
