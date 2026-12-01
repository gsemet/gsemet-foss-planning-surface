# CR-534 verification

Head: 15b8453b92af6dc92557a1cf935aa0a4292e1998

Method for claims 1 to 3: a scratch project under `work/scratch/` (its own `git init`, removed at the
end), run with the worktree's CLI and no `--project` (`uv run --no-sync --project
<worktree> chantier`, cwd the scratch repository, `CHANTIER_CONFIG_HOME` in the scratch folder).
Real `file` x4 and `open --mode stack --slots 4` made batch-01 (CR-101..CR-104), `foreman set
local_foreman_t --epoch 1` took the seat; each case then sets the CRs' `status`, `pr`, `stacked`
and the batch's `stack_agent` in `batch.json` with `verifier/setcase.py`, and runs `status` and
`next --epoch 1`. Full outputs: `verifier/evidence/case-*.txt`.

## 1. First stack: two ready with a PR, none stacked, no stack driver: due, new words

At 15b8453. `python setcase.py first; chantier status; chantier next --epoch 1`
(`verifier/evidence/case-first.txt`):

```text
stack: take stack now: CR-101, CR-102 ready with a PR, not stacked yet (`take stack --epoch <n>`)
due: take stack now: CR-101, CR-102 ready with a PR, not stacked yet (`take stack --epoch 1`)
```

Both exit 0. PASS.

## 2. Partial merge: CR-101 merged and stacked, CR-102 and CR-103 ready with a PR, not stacked, no stack driver: due, naming those two, no `restack owed`

At 15b8453. `python setcase.py partial` (`verifier/evidence/case-partial.txt`), then again with the
events of the merge appended to `events.jsonl` (`order` merged CR-101, then `ship` CR-102, CR-103,
as the spec's `test_next_advice.py` row) (`verifier/evidence/case-partial-merge-event.txt`):

```text
$ chantier status | grep -E '^stack: |take stack|restack'
stack: take stack now: CR-102, CR-103 ready with a PR, not stacked yet (`take stack --epoch <n>`)
$ chantier next --epoch 1
due: a free slot (0 of 4 held): take CR-104 (`take CR-104 --epoch 1`)
due: take stack now: CR-102, CR-103 ready with a PR, not stacked yet (`take stack --epoch 1`)
(next exit 0)
```

No `restack owed` line in either output. PASS (before this change, the merged-and-stacked CR-101
silenced it: the removed `any(x.stacked for x in d.crs)` and the old row
`[cr(1, status="merged", stacked=True), cr(2), cr(3)] -> []` in the diff).

## 3. No take-stack line: a stack driver recorded / every ready CR stacked / only one unstacked ready CR

At 15b8453. `python setcase.py driver|allstacked|oneleft; chantier status | grep -E
'^stack: |take stack|restack'; chantier next --epoch 1`:

- `driver` (CR-101, CR-102 ready, not stacked, `stack_agent=agent-s`): status grep empty; next:
  `due: a free slot (0 of 4 held): take CR-103 (...)` only.
- `allstacked` (CR-101, CR-102 ready and stacked): status grep empty; next: the free slot only.
- `oneleft` (CR-101, CR-102 stacked, CR-103 ready not stacked): status grep empty; next: the free
  slot only (`take CR-104`).

All exit 0. PASS (`verifier/evidence/case-driver.txt`, `case-allstacked.txt`, `case-oneleft.txt`).

## 4. The old words are gone

At 15b8453, in the worktree:

```text
$ git grep -n "no stack made yet"
(exit 1, no match in the whole tree)
$ git grep -n -e "no stack made yet" -e "first `take stack`" -e "batch's first stack" -- skills/chantier/scripts/cli/src skills/chantier/scripts/cli/tests scenario skills/chantier/references
skills/chantier/references/topics/mode-switch-p1.md:8:- To a stack: `help stack` before the first `take stack`. ...
```

The one hit speaks of the first stack itself, which the spec (section 3) keeps as true. PASS.

## 5. Tests at the head

At 15b8453, `skills/chantier/scripts/cli`:
`uv run --no-sync --project <worktree> pytest -q tests/test_stack_due.py tests/test_next_advice.py -rA`

```text
68 passed in 21.28s
PASSED tests\test_stack_due.py::test_a_stack_is_due[crs0-batch0-due0] ... [crs17-batch17-due17]  (18 rows)
PASSED tests\test_next_advice.py::test_due_lists_each_kind_in_its_order_with_the_batchs_epoch[take stack]
PASSED tests\test_next_advice.py::test_due_lists_each_kind_in_its_order_with_the_batchs_epoch[take stack after a merge]
```

PASS. `test_due_lists_each_kind...` asserts `len(got) == len(want)`, so the partial-merge row
(`[LATER_STACK, "CR-2, CR-3 handed back "]`) proves no `restack owed` line beside it.

## 6. The specification's Evidence rows are present

At 15b8453, `git diff 72e905f7..HEAD -- skills/chantier/scripts/cli/tests scenario`:

- `test_the_first_stack_is_due` renamed `test_a_stack_is_due`, module docstring changed, and the
  `scenario/README.md` reference names `test_stack_due.py::test_a_stack_is_due`: present.
- Rows: `[cr(1, stacked=True), cr(2)] -> []` (kept); `[cr(1, merged, stacked), cr(2), cr(3)] ->
  ["CR-2","CR-3"]`; `[cr(1,s), cr(2,s), cr(3), cr(4)] -> ["CR-3","CR-4"]`; `[cr(1,s), cr(2,s),
  cr(3)] -> []`; `[cr(1,s), cr(2,s)] -> []`; `[cr(1,s), cr(2), cr(3)]` with `stack_agent` -> `[]`;
  `[cr(1, merged, s), cr(2, s), cr(3), cr(4, pr=None)] -> []`: all present; the existing rows
  (dependency not ready, release, fix, parallel, paused) kept.
- `stack_line` words asserted with `not stacked yet (`take stack --epoch <n>`)`: present.
- `test_next_advice.py`: `STACK` takes the new words; row `take stack after a merge` added.
- `scenario/run_scenario.py`: the expected first-stack line takes the new words; the later absence
  checks kept (one comment text corrected). PASS.

## 7. CI and the PR description

At 15b8453: `gh pr view 507 --json headRefOid` -> `15b8453b92af6dc92557a1cf935aa0a4292e1998`;
`gh pr checks 507`: just check macos/ubuntu/windows pass, just eval-dry-run pass, just scenario
(ubuntu-latest) pass. The long gate is waived for this CR (O-11, stack; validated by CR-546): no
gate run here. The description's table, words, grep proof and Known gaps match what was observed
(its gap: `due`'s docstring in `status/due.py` line 173 still says "(and the first stack)",
confirmed by `grep -n "first stack" status/due.py`; outside the spec's grep words, cosmetic). PASS.

VERIFIED
