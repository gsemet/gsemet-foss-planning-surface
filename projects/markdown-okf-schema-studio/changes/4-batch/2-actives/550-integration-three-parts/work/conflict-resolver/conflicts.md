# CR-550 conflicts

Rebase: `git rebase --onto origin/chantier/batch-12/cr-518-... 7e4189d8`. New head 4dc08357 (commits 777d21eb, 4dc08357).

1. `.agents/guidelines/ci.guidelines.md` (commit 1): base added the PR-concurrency sentences; CR-550 reworded "two legs" to three integration legs. Kept both: concurrency text, then the three-leg `integration` / two-leg `stress` sentence.
2. `requirements/tiers/log.md` (commit 1): base added the "new push cancels older CI run" entry; CR-550 added its own entry. Kept both, base entry first.
3. `SwRS-MDOKFSTUDIO-CORE-076.md` Verification notes Method (commit 2): took the base paragraph (has S14 perf and S13 concurrency text, S13 renumbering) and applied CR-550's three edits: integration three legs / stress two legs, "three integration parts together", "all three passed".

No BOM changed; no conflict markers left.

Fast gate: `just check` run in the worktree: passed (all 15 steps, 235 s).
