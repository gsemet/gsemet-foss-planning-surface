# CR-690 verification

Result: VERIFIED (C1 to C8 pass; C5 with the closed-record note below)
Head: 6d443cd2bac4084634fe27b3d5702f63b0dfe77f
open: none

## How it was run

All at head 6d443cd2, without `--save`; nothing written into the workspaces. Base = 72474399.

- `WT` = `~/Projets/chantier.worktrees/batch-37-CR-690`, `EVAL` = `~/Projets/chantier-eval`, proofs in `work/verifier/evidence/`.
- Scorecard: `uv run --no-sync --project WT python WT/evals/kit/cost_scorecard.py EVAL/<workspace>` (`uv sync --locked --check --project WT`: exit 0).
- Base: the same command on `git archive 72474399 evals skills`, unpacked under `work/scratch` (removed after).
- `work/verifier/compare.py <kit> evals/results/cost-real-foreman-2026-12-17-run13.json <workspaces>`: figures against the saved file, and each agent's brief, help and card characters. Output: `compare-head.txt`, `compare-base.txt`.
- Run 13 = `real-foreman-2026-12-17`, run 12 = `real-foreman-2026-12-12`. Text read counts cards too (`02-answers.md`, over the specification).

## Claims

C1: pass, 6d443cd2. Run 13 (exit 0, `run13.md`), row `characters read, briefs, help and cards, highest agent`: cr-driver 52321, stack-driver 40943, foreman 46183. `### Drivers`, column `text read`: CR-101 41454, CR-102 36277, CR-103 44525, CR-104 52321, CR-105 50080, stack driver 40943, as in the specification's table. The label says "and cards" where the specification's C1 does not: the answers' definition. `compare-head.txt`: brief and help per agent match the table, card 0 for each.

C2: pass, 6d443cd2. `run13.md`, `### Targets`: `met` driver-text-read 52321 (<= 52,321), `met` stack-driver-text-read 40943 (<= 40,943), `met` foreman-text-read 46183 (<= 46,183). Each equals its limit.

C3: pass, 6d443cd2. Run 12, exit 0 (`run12.md`): `missed` stack-driver-text-read 42897; `met` driver-text-read 49575; `met` foreman-text-read 45078.

C4: pass, 6d443cd2. `run13.md`: no `driver-commands` line; `missed` driver-calls calls_highest 51, target <= 45. `cost-targets.json` has no `driver-commands` entry; `diff run13-base.md run13.md` shows that line removed (base: `missed` driver-commands 58) and `driver-calls` unchanged.

C5: pass, 6d443cd2, with a note. `... real-foreman-2026-12-17 --against evals/results/cost-real-foreman-2026-12-03-run8.json`: exit 0 (`run13-against-run8.md`), run 8's column reads `unknown: no ...text_read_highest in the figures` on every row of the new figure. Against `cost-real-foreman-2026-12-17-run13.json` (`compare-head.txt`): the only added keys are `text_read` (6) and `text_read_highest` (10), none gone, `schema: 1`, every transcript figure equal.
Note: 7 values differ: `wall_clock_minutes` and quality `audit`, `audit_failed`, `judge`, `judge_fails`, `rounds`, `not_verified` read `unknown` where the file holds values. The explanation holds: the saved file has no `record: closed`, the workspace is now a closed record (`close` removed `events.jsonl`). Base code gives the same 7 differences (`compare-base.txt`), and `diff run13-base.md run13.md` holds only the note, the new rows, the new column and the targets: the CR changes none of them. Those 7 cannot be recomputed today.

C6: pass, 6d443cd2. `run13.md` line 5, before `### Figures` (line 7): "This eval does not show what a real CR costs: run 13 cost $2.19 per CR, batch-37 $8.82 as measured on 2026-12-24 while it was running. The eval has no long wait, a small `AGENTS.md` and no spec-writer." Same line in `run12.md`. The two dollar figures are fixed text from the specification; not remeasured.

C7: pass, 6d443cd2. `git diff origin/main...HEAD -- evals/README.md`, read: under the report's `## Cost scorecard` bullet, "Keep the block's line on the eval's cost, and do not give the eval's dollars per CR as what a real CR costs."; the `kit/cost_scorecard.py` table row names "the text read per agent (briefs, help and cards: the highest agent of each scope, and each Driver's)". `evals/SCORECARD.md` unchanged.

C8: pass, 6d443cd2. `gh pr checks 746`: `just eval-dry-run (ubuntu-latest)` pass (job 160381295010), `(windows-latest)` pass (job 160381295597), both on the merge of 6d443cd into 72474399; each log: "ok cost-scorecard: claude: 88 calls, ..., t3code: 90 calls, ...". Local `dry_run.py --case cost-scorecard`: exit 0, "1 of 1 cases as expected" (`dry-run-cost-scorecard.log`). `git diff --name-status 72474399 6d443cd2`: `evals/README.md`, `evals/kit/cost-targets.json`, `evals/kit/cost_scorecard.py` only, so no test and no dry-run case added.

## Cards counted (the answers' definition)

pass, 6d443cd2. Runs 12 and 13 read no card, so run 8 (`real-foreman-2026-12-03-run8`) exercises it (`compare-head.txt`): cr-driver highest 118196 with cards against 91834 without; foreman 138862 against 111356; stack-driver 82902 against 72585; each equals the scope figure, and its three targets read `missed`.

## Posted claims (`work/pr-body.md` and PR 746's body)

- Deliverables, Blast radius, Autonomous decisions, Known gaps, Impacts: match the diff and C1 to C6 above (3 files, eval kit and README; exit 0 with missed targets; keys only added).
- "asserts nothing about the new figure, column, targets or note": no match for them in `evals/kit/dry_run.py` or `tests/`.
- "before at `7247439`, after at `6d443cd`": `run13-base.md`/`run13.md`, `run12-base.md`/`run12.md`.
- CI green at 6d443cd: `gh pr checks 746`, all six jobs pass. Head of PR: 6d443cd2.
- Long gate: none owed (eval kit only); `just scenario (ubuntu-latest)` passes at the head.

Wording: Test plan: "- [ ] CI green at `<sha7>`" -> "- [x] CI green at `6d443cd`"
