## Summary

When a release is running and a change request does not wait for it, `status` told the owner the opposite of the fact: a ready change request read "PR in draft ... do not merge: waits for <release>", as if the change request were waiting for the release. The release does not wait for it, and the line named no way out.

The reading and the table label now say the fact and the command that fixes it: `<release> does not wait for it: order after <release> --add <cr>`. A held change request reads the same words in its `do not merge:` line, in the tables, in the CR's own status files, in the now line of a change request's working session and in the refusal of `stack --out-of-draft`. One `status` no longer shows "waits for" and "does not wait for" for one change request.

## Deliverables

Before and after, for a ready CR that a running release does not wait for (`<release>` is the release, `<cr>` the change request):

| Where | Before | After |
|---|---|---|
| `do not merge:` line (`status`, `judge`) | `do not merge: waits for <release>` | `do not merge: <release> does not wait for it: order after <release> --add <cr>` |
| table label | `🟤 PR in draft, waits for <release>` | `🟤 PR in draft, <release> does not wait for it: order after <release> --add <cr>` |
| draft clause | `its PR <link> is a draft on the forge; it waits for <release>` | `its PR <link> is a draft on the forge; <release> does not wait for it: order after <release> --add <cr>` |
| refusal of `stack --out-of-draft` | `<cr>: it stays a draft: it waits for <release>` | `<cr>: it stays a draft: <release> does not wait for it: order after <release> --add <cr>` |

The label and the line of a held change request now never differ, whichever of the three readings it has:

```mermaid
flowchart LR
    held_reason["stack_words.held_reason"] --> line["do not merge: line<br/>(status, judge, handed back:)"]
    held_reason --> label["status/words.state_label<br/>🟤 PR in draft, reading"]
    held_reason --> clause["held_words → draft_clause<br/>and refuse_held_draft"]
    draft_waits["stack_words.draft_waits<br/>(branch, turn, apart hold)"] --> label2["🟤 PR in draft, waits for …"]
```

Choices made:

- `held_words` is now the whole clause (it carries its own "it" where the reading needs one), so the two sentences that read the text after "it" stay grammatical.
- `draft_waits` loses its three release-hold branches; it answers only what a PR in draft waits for besides a release's hold. The label of a PR waiting on the CR under it, on a branch or on its turn keeps `waits for …`.
- The reading names the command whatever the release did; for a release that has acted, the command is refused with the act and the routes left, which is the answer the owner needs.

## Blast radius

Grade: 1

Only words change: the text of one reading, the label built from it, and the cards, docs and scenario text that quote it. The logic of which CR is held, the rails and the orders are untouched. A `git revert` restores the previous words.

## Autonomous decisions

- The held label is built in `state_label` rather than through a new `label` argument: a sixth argument breaks the project's lint limit, and the output is the one the specification gives.
- The cards the specification names as `merge-words-p1/p2` and `release-chief-p1/p2` are `merge-words.md` and `release-chief.md` in this tree (pages were joined earlier); the same edits were made there.

## Known gaps

- No screenshot of the pane from a real session. The board pane draws the new label unchanged and its test holds the exact text, but no screenshot of a PR in draft held by a running release, from a real Claude Code session running this head, is attached.
- The reading names `order after <release> --add <cr>` for a release that has acted too. There the command is refused with the act and the routes left, and it can also be refused for a CR the release cannot wait for alone; the reading points to the command and does not promise that it is accepted.
- With several running releases that do not wait for the CR, the reading names one command for each. The commands of the later releases may be refused by the rule that a later release cannot be added.

<details>
<summary>Details</summary>

## Changes

- `stack_words.py`: `held_reason` words a running release's hold as `<release> does not wait for it: order after <release> --add <cr>` (one part per release, joined by `; `); `held_words` returns the whole clause; `draft_clause` and `commands/release_rail.refuse_held_draft` print it with no "it" of their own; `draft_waits` loses its release-hold branches.
- `status/words.py`: `state_label` gives a PR in draft that a release holds the label `<icon> PR in draft, <reading>`; every other PR in draft keeps `waits for <what>`.
- Cards and docs that quoted the old reading: `concepts.md`, `status-layout.md`, `topics/merge-words.md`, `topics/refusals-to-say.md`, `topics/release-chief.md`, `docs/boards.md`, `scenario/README.md`.
- Tests: the reading tests of `test_releases_several.py` and `test_release_order.py` are rewritten; `test_held_label.py` checks the three readings across `state_label`, the batch and CR STATUS files and the `handed back:` line, and that no shipped card, doc or scenario text quotes the old reading; `hooks/register.test.tsx` gains the new label; the scenario's checks quote the new reading.

## Human decisions

- The reading and the table label follow the fact, with the release's own id and the exact command.
- The change follows the one that makes the named command work on a started release that has not acted; this one changes words only, nothing about the orders.
- The pane's screenshot is named in Known gaps unless one is supplied.

## Impacts

The words of a held change request change in `status`, `judge`, the STATUS files, the board's table and the pane, and in two refusals. No other behaviour changes. No visual change beyond the label text.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_held_label.py`, `test_releases_several.py`, `test_release_order.py`, the pane's label fixture
- [x] Local gates at `022626f`: `just check` pass, `just eval-dry-run` pass (at `ae3f8e3`; the later commit changes one test file), `just mod` pass (hooks suite 130 pass), long gate `just scenario` pass on Windows
- [x] Evidence: before at `882959a` (the old reading), after at `022626f` (the tests above read the new one)
- [x] Review: approved at `ae3f8e3` and, for the follow-up test fix, at `022626f`
- [x] Verified at `022626f`
- [x] CI green at `022626f`

## Internal references

- CR-552 `reading-of-a-cr-a-running-release-does-n`: follows CR-551 `release-waits-edit` in the batch.

</details>
