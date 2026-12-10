## Summary

The help pages and role cards grew back after being cut, because no test held a total: the guards held one figure per topic and one per role brief, and a change that grew a text raised its figure. Two totals now hold the card text as a whole, so adding text means raising a figure where every reviewer sees it, or removing as much elsewhere.

## Deliverables

One test, `test_the_cards_stay_within_their_totals`, replaces the per-topic figures. Sizes are in bytes, with CRLF counted as LF:

| folder | at `511b6e37` | at `db66052` | figure |
|---|---|---|---|
| `references/topics` | 353,206 | 361,930 | 362,000 |
| `references` | 651,601 | 679,842 | 679,900 |

When a total is passed, it fails with:

```
references/topics: 362,001 bytes, past its figure 362,000: raise the figure in this PR, or remove as much text elsewhere
```

The `review_by` mark, which no longer served, is gone from `topics.json` and from the CLI.

## Blast radius

Tests, one unused key of `topics.json` and the code that read it; a plain `git revert` restores the previous behaviour. `help` prints the same text.

Grade: 1

## Autonomous decisions

- The test that holds the 11,000-byte ceiling of `help cr-path` read the removed per-topic figures; it now measures the page itself, with the same ceiling.
- The test against the mark's return requires each shipped topic to hold exactly `readings`, `roles` and `trigger`, so it also refuses any other new key.

## Known gaps

- Both folders are larger than at `511b6e37` (topics +8,724, references +28,241 bytes): features merged since added more card text than the cleanups cut. The totals hold the size from here on; they do not bring it back down to that point.
- The margins are small (70 and 58 bytes): a later change that adds more than 58 bytes of card text, net of what it removes, raises a figure.
- No single topic is bounded any more, apart from `cr-path`.
- The long gate ran on Windows locally and on Linux in CI (`just scenario (ubuntu-latest)`, at `db66052`); macOS has no scenario run, only CI's `just check`.

<details>
<summary>Details</summary>

## Changes

- `test_help_topics.py`: the per-topic figures and their test are removed; the two totals and the check on the topics' keys are added; the check that no `verifier-review-box` topic returns moves to the test of the pages held in cards.
- `topics.json`: the 23 `review_by` keys are removed, nothing else changes.
- `commands/help.py`: the `review_by` field, its check and its version pattern are removed.
- `test_help_pages.py`, `test_cr_path.py`: adjusted to the above.

## Human decisions

- The guard holds the two totals only, not one figure per topic.
- This was started now, with the remaining cleanup.

## Impacts

A change that grows the help pages or role cards past a total fails the tests until the figure is raised or text is removed.

## Test plan

- [x] New or changed tests at `db66052` (they fail on the previous code, `a80a694e`): on a scratch copy with one page grown past the topics figure, the new test fails with the line above, followed by the same line for `references`
- [x] Local gates at `db66052`: `just scenario` passed on Windows (every unit; `parallel` 325/325, over its time budget); the PR's CI is the pre-push gate for the rest
- [x] Evidence: `help session-shell` prints the same text at `a80a694e` and `db66052`; `rg review_by skills/` finds nothing at `db66052`
- [x] Review: approved at `db66052`
- [x] Verified at `db66052`
- [x] CI green at `db66052`

</details>

## Internal references

CR-617 "A total size test that keeps the cards from growing back", batch-35.
