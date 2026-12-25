# CR-683 restack on CR-682
result: rebased 42f232a (base 819fd0a) onto 5479cc5; new head d038a459, one commit, tree clean, not pushed
fast gate: `just check-changed 5479cc57` after the rebase: exit 0, 4253 passed, 22 skipped, lint and release-notes ok (log: check-changed.log)
not run: the long gate `scenario`; the scenario steps of CR-682 and CR-683 have not run together
open: none

## scenario/README.md, remote-driver unit
Both kept: CR-682's sentences (gate turns, `gate --resend`) end the CR-386 sub-item as in the base, then CR-683's "second machine described at one slot" bullet follows. The test reference both sides carried appears once.

## references/topics/remote-driver.md, "The Foreman and the Chief of Staff"
CR-683's six bullets replace the two old ones (user's word only with none described; the Foreman chooses once described; stack batch). CR-682's two new bullets (lost Driver, `cleanup:` line) follow, unchanged.
With environments described, the lost-Driver bullet's "`take` with `--environment <name>`" also needs `--why` (CR-683's rule, given in the bullet "Elsewhere" and by the refusal). Text left as CR-682 wrote it.

## commands/brief.py, imports
Both kept: CR-682 side's `driver_notes` imports (CR-687), and CR-683's move of `stack_block` to `commands/take_stack.py` (dropped from the `driver` import; the `take_stack` import was already merged).

## tests/test_help_topics.py, text budgets
Both comment sets kept. The figures are those of the merged text: TOPICS_TOTAL 393_400 (393,357 bytes), REFERENCES_TOTAL 748_500 (748,427 bytes). Neither side's figure covered both (first try 392_600, the two raises added, failed the test by 757 bytes).

## Not touched
The defect that blocks the CR (`playbook/edit.py` `_flat` with environments described) is not part of the restack.
