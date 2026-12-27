# Verify CR-696, description pass

Result: VERIFIED
Head: 2e0134008d7b785883e21d32924c5a37c56e0f05
open: none

Judged: the items the last check failed and the text changed since, on the body posted on https://github.com/gsemet/chantier/pull/757, at head 2e0134008d7b785883e21d32924c5a37c56e0f05 (`gh pr view 757 --json title,body,headRefOid`; worktree `git rev-parse HEAD`: same SHA). The posted body is the text of `work/pr-body.md`. `git diff --no-index work/scratch/pr-body.checked-1.md work/pr-body.md`: three lines changed (the Known gaps scenario bullet, Impacts, the unchecked Test plan line). Everything else is carried from the check of 2e01340, same head. The full pass is `verify.md`.

## D1: it renders

D1: pass. `gh api repos/gsemet/chantier/pulls/757` with `Accept: application/vnd.github.full+json`, `.body_html`: the three changed lines render in their list, paragraph and task item, inside the sections they had.

## D2: it matches the diff

D2: pass, carried from 2e01340: same head, and no changed line adds or drops a claim about the diff.

## D3: the failed item and the changed facts

D3: pass.

- "A first run, with nine of its ten units over their time budget, failed three watcher checks of one unit": `work/gates/20261227-093707.log`, ten units, `gitlab` alone `ok`, eight `over budget`, `surface-board` `FAIL` 410/413 with three watcher checks and `WARN surface-board ... over its budget: 1813.8 s > 780 s`.
- "a second run, on a machine at full CPU load": `log CR-696`, note of 10:10:02Z, "with the CPU at 100 percent". The CPU claim now covers this run only.
- "passed that unit, but two units that had passed in the first run timed out and the run was stopped": `work/gates/20261227-101831.log`, `surface-board 413/413`, `parallel` and `stack` `timed out`, `result: stopped ... no pass`; first log, `parallel 325/325`, `stack 338/338`.
- "has not passed in a single run on Windows at `2e01340`" (Known gaps and Test plan): the only two gate logs in `work/gates/` are the two above, neither a pass; the box stays unchecked.
- "passes in CI on Linux": `gh pr checks 757`, `just scenario (ubuntu-latest) pass`.

## D4: gaps, decisions, tickets, project rules

D4: pass, carried from 2e01340: same head; the gap bullet is still there under `**UNVERIFIED:**`.

## Wording

Both wording items of the last check are posted as proposed. None new.
