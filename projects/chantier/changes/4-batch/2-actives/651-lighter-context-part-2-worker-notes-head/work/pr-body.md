## Summary

A CR Driver stays open for the whole life of its CR, and everything it reads is paid again at each call. It reads its workers' notes files whole, and two CLI outputs (`status`, the `context:` line) give it far more than it needs. This makes each notes file open with a short verdict block the Driver reads first, and shortens those two outputs.

## Deliverables

- Each worker notes file (`verify.md`, `r<n>.md`, `investigation.md`, `diagnosis.md`, `conflicts.md`) opens with a block of at most 15 lines: the verdict or result, then the open points with the heading holding the detail (`open: none` when there is none). The detail keeps its length. An unmarked checklist item counts as open. `verify.md` gets its block last, before `verdict`, with the `Head:` line inside it.
- The Driver card reads that block, then only the range the next step needs; a right file with no block is read by headings, noted, and not restarted. `restart.md` and `conflicts.md` send to the block first.
- `status <cr>` prints the batch's first line, the CR's row with its waits and `handed back:` line, the rows of the CRs directly stacked on it and under it (merged ones included), and `full: status`. Plain `status` is unchanged; `--refresh`, `--since`, `--epoch` and `--stop-heartbeat` are refused with it.
- On T3 Code and Copilot, `round`, `note` and `phase` print `context: not measured` alone. Claude Code and the other commands keep the whole line.
- The Driver card bars `git worktree list`; the host table in `docs/agents-and-models.md` follows the new line.
- The cards stay within their size totals, neither raised.

## Blast radius

Grade: 1. Card text, one new optional argument of `status`, and a shorter line on two hosts; a plain `git revert` restores the previous behaviour.

## Autonomous decisions

- The card edits are paid for by cuts in the cards edited (an overflow clause, small trims, one duplicated bullet), with no rule lost.

<details>
<summary>Details</summary>

## Changes

- Cards: `coder.md`, `verifier.md`, `investigator.md`, `debugger.md`, `conflict-resolver.md`, `topics/cr-path.md`, `topics/restart.md`, `topics/conflicts.md`.
- CLI: the `status` argument and its one-CR view, `commands/context_size.py` and its callers in the Driver's commands.

## Human decisions

- A block of at most 15 lines, then reads by range; no length limit on the notes or on `pr-body.md`.
- A right file with no block: read by headings, a note, no restart.
- `help` pages are not shortened here.

## Impacts

A Driver reads less of each worker file and of `status`; a Driver on T3 Code or Copilot sees a one-line `context:`. The CLI checks none of the block rules: they are card rules.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `c4d0f62` (round 4 diff): `just check-changed` pass; long gate `scenario` (Windows) pass at `31dc1d6`
- [x] Evidence: after at `31dc1d6`, `work/verify.md` (claims 1-6); no before run: card text and a short CLI line
- [x] Review: approved at `c4d0f62`, committed as `31dc1d6`
- [x] Verified at `31dc1d6`
- [x] CI green at `31dc1d6`: 8 of 8 jobs pass

</details>

## Internal references

CR-651, batch-36, part 2 of `lighter-context`.
