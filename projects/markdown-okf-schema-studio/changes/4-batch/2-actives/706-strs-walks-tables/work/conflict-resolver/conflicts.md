# CR-706 rebase on origin/main 1b846272
- Result: done, head 8791dabc6108c476cb4158772267f786ee2343dd (c8534e31, 8791dabc); no merge commit, tree clean, not pushed.
- Fast gate: `just check` (output to work/scratch/resolver-just-check.log): passed, total wall time 1742.7 s.
- Also passed: scripts/requirements_log.py (unchanged), `just requirements-ids-check` (0 ids added), `just dev`, `npm run compile` + `npm run bundle`.
- Also passed: `npm run test:walks` 44/44 (Chromium required), test/build/test_workflows.py 128/128, howWeTest 13/13.
- Not run: CI; no run has had the four acceptance shards together.
open: none

## Commit 1 (was 66d92d1c, now c8534e31)

### .github/workflows/ci.yml, job `acceptance`: limits and comment
Base 5/3 min; main kept 5/3 with a newer measure (ce3cc480); this commit raised to 30/20 while table-editing had no measure, and the next commit set 5/3 back.
Choice: 5/3 in this commit already, since table-editing is now measured; one comment citing runs 52125631064 and 52155229422.
The step limit (20) and its comment had merged in without a conflict marker: set back to 3 and "Below the job's 5 minutes".

### .github/workflows/ci.yml, `matrix.group`
Choice: both entries, in e2eGroups.ts order: rendering-core, table-editing, lifecycle-sync, trust-security.

### docs/how-we-test.md, "Groups with acceptance files"
Choice: both entries, same order. Both prose sentences had merged cleanly.

### requirements/guidelines/project.guidelines.md, acceptance groups
Choice: both entries, same order.

## Commit 2 (was 451b8963, now 8791dabc)

### .github/workflows/ci.yml, comment of the `acceptance` limits
Choice: one comment with the slowest shard (trust-security 134 s job / 89 s step) and both new shards
(lifecycle-sync 96/56, run 52125631064; table-editing 77/31, run 52155229422, read with `gh run view`).
This replaces the commit's 64/32 and 133/88 of run 52146913913, an earlier head. Limits stay 5/3.

## Auto-merged, checked
- test/walks/bench.ts: `documentChanges()` counter kept, page server imported from test/walks/pageServer.ts; tables walks pass.
- requirements/tiers/log.md: CR-706 entry on top of 2026-12-27, main's entries intact.
