# CR-706 rebase onto origin/main (dfb40f9f)

Result: rebase done, head 8558425ac25589cf54cb1476c4aa690606036ed2 (was d929a612), one commit, tree clean.
Gate: `just check-changed origin/main`: pass, exit 0 (5507 passed, 39 skipped; release notes ok). Log `work/gates/check-changed-rebase.txt`.
Gate: `just mod`: pass, exit 0 (137 pass, 0 fail). Log `work/gates/mod-rebase.txt`.

open: none

## Conflicts

1. `docs/chantier-web.md`, the title-row and tabs paragraph. Base added the sentence on a card naming another machine; ours renamed "ask the Chief of Staff to". Kept: base's paragraph with "ask the Site Manager to".
2. `skills/chantier/references/site-manager.md`, "Rare cases". Base added `add-machine` (in `chief-of-staff.md`); ours renamed `stack-changes-chief`. Kept: base's line with `stack-changes-site-manager`.

## Old name added by 78bc0764..origin/main, renamed in the same commit

- `skills/chantier/references/topics.json`, topic `add-machine`, `roles`: `chief-of-staff` to `site-manager`.
- `skills/chantier/scripts/cli/tests/test_environment_shown.py:87`: the expected role set, the same.

Nothing else: the added lines of that range were searched for `chief`, `staff` and `cos` (any case), which also covers a name split over lines. The two other hits were in the two conflicted hunks above.

## Search of the resolved tree

`work/investigator/search.py`, leaving out `docs/proofs/`, `docs/release-notes/` and `evals/results/`: no `CoS`. The old name remains only in readers of old data, their tests and fixtures (`evals/kit/audit.py`, `behaviour.py`, `dry_run.py`, `behaviour-fixture/`, `core/steering.py`, `web/js/model/receipt.js`, `test_board_activity_client.py`, `test_cost_receipt.py`).
File names with the old short words: the fixture `s-cos.jsonl` and the internal `commands/cost/chief.py`.

## Not run

`just eval-dry-run` and the scenario were not run after the rebase.
