# Conflicts: rebase on origin/chantier/batch-12/cr-518-... (7e4189d8)

Rebased two commits, now 022d1406 and 531acfe4. No merge commit.

- `.agents/guidelines/ci.guidelines.md` (rule 13 text): kept CR-518's "A red `perf` does not fail `report` or `checks`: it blocks only the tag (rule 14)" and this CR's "integration is three legs and stress two" wording.
- `.github/workflows/ci.yml` (`heavy` input description): integration in three parts of 10 minutes at most, plus CR-518's perf job clause.
- `test/shared/runnerArgs.ts`: kept CR-518's `PerfLaunch` type and the `perf` mode; `IntegrationPart` is "1" | "2" | "3".
- `requirements/.../SwRS-MDOKFSTUDIO-CORE-076.md` (Verification notes): kept CR-518's S13 text and "those five" criteria; applied this CR's changes (three-leg integration matrix, three integration parts, "all three passed").

Fast gate: `just check` run in the worktree: passed (all 15 steps, 163.6 s).
