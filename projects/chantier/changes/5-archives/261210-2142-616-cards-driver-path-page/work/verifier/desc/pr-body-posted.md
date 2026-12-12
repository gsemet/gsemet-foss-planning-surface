## Summary

A CR Driver's ordinary path (rounds, ship, CI, closing, hand-back) was spread over seven help pages, and it read several of them more than once. This change makes them one page, `help cr-path`, without what the CLI's own `next:` lines already say.

## Deliverables

- `help cr-path`: one page for workers and prompts, a round and its review steps, commit, push and PR, the closing and the ready hand-back. It is read once, before the first step; the CR Driver's card says so.
- `help commits`: the commit-message rule, on its own short page, for the Stack Driver and the Release Driver. The CR Driver reads it at the end of `cr-path`.
- The seven old topic names are gone, with no alias.

| Printed size (bytes) | Before | After |
|---|---:|---:|
| The path: seven topics, each page printed once | 14,912 | 10,974 (`cr-path`, commit rule included) |
| `commits` alone | - | 569 |
| CR Driver's start brief | 8,452 | 8,174 |

## Blast radius

Text of the plugin's cards, one scenario check, one docs table and the tests that read them; one docstring. A plain `git revert` restores the previous pages.

Grade: 2

## Autonomous decisions

- `topics/restart.md` pointed at `help closing`; it now names `help cr-path`.
- Two repeats of the card were dropped from the page: "never `-A` or `.`" and "never your edit".
- No CLI line names the new page: the Driver's card does. The card's compaction line is unchanged.
- The page no longer names the steps `phase` records; it says "Before any other".
- The page still gives the order from the rebase to the `verifier`: `next` has no step for the ordinary rebase or the checks before the first push.

## Known gaps

- `help cr-path` prints 10,974 bytes, close under its 11,000-byte ceiling: a rule added to the page needs room made first.
- Two small wordings of the old pages are not restored: the matrix checklist says "flow that proves it" rather than "the real flow", and the matrix probe no longer says to check its reply as a Verifier's.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/topics/cr-path.md` and `commits.md` (new); seven pages deleted; `topics.json` updated.
- Pointers updated in the Driver, Stack Driver and Release Driver cards, `concepts.md`, `restart.md`, `docs/protective-rules.md` and a docstring.
- Tests pin one phrase per protective rule in the new pages; the scenario's closing check reads `cr-path.md`.

## Human decisions

- Do the remaining card cleanup now.
- The page keeps every protective rule, under a ceiling of 11,000 bytes rather than the 7,000 first planned.

## Impacts

`help cr-ship`, `help closing` and the five other old names are now unknown topics.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `4090cdf`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `14b78cd`, after at `4090cdf`
- [x] Review: approved at `4090cdf`
- [x] Verified at `4090cdf`
- [x] CI green at `4090cdf`

</details>

## Internal references

CR-616 (batch-35).

