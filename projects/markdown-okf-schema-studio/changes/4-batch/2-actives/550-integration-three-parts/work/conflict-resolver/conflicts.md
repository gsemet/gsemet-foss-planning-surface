# CR-550 conflicts (rebase on origin/main, after CR-549)

Rebased the single commit; new head 06ff19a0 on 36f5a11c. Rule: CR-549's four visual parts plus CR-550's three integration parts.

- ci.guidelines.md, pages.yml, AGENTS.md, CONTRIBUTING.md (2 hunks), docs/how-we-test.md, justfile: four visual parts (visual to visual-4) and three integration parts (1, 2, 3).
- requirements/tiers/log.md: kept both entries (CR-549 then CR-550).
- SwRS CORE-076 (4 hunks): S-run GIVEN lists `integration (1)`, `(3)`, `visual` to `visual-4`; artifact rows list visual 1-4 and integration 1-3; "other parts keep their outputs"; integration stage row from CR-550 (three legs).
- scripts/select_e2e_run.py docstring: four visual and three integration parts, two-part runs refused.
- test/build/test_select_e2e_run.py (3 hunks): ATTEMPT_1, the parts tuple and the parametrize list hold visual 1-4 and integration 1-3.
- Non-conflicting merges (ci.yml, tests) left as git merged them.

Fast gate: `just check` run in the worktree: passed (15 steps, 257.9 s), no failing lines.
