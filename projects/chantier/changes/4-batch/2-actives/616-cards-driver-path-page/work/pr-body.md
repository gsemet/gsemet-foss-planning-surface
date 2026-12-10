## Summary

A CR Driver's ordinary path (rounds, ship, CI, closing, hand-back) was spread over seven help pages, and it read several of them more than once. This change makes them one page, `help cr-path`, without what the CLI's own `next:` lines already say.

## Deliverables

- `help cr-path`: one page for workers and prompts, a round and its review steps, commit, push and PR, the closing and the ready hand-back. It is read once, before the first step; the CR Driver's card says so.
- `help commits`: the commit-message rule, on its own short page, for the Stack Driver and the Release Driver. The CR Driver reads it at the end of `cr-path`.
- The seven old topic names are gone, with no alias.

| Printed size (bytes) | Before | After |
|---|---:|---:|
| The path: seven topics, each page printed once | 14,865 | 10,833 (`cr-path`, commit rule included) |
| `commits` alone | - | 569 |
| CR Driver's start brief | 8,373 | 8,095 |

## Blast radius

Text of the plugin's cards and the tests that read them; one docstring. A plain `git revert` restores the previous pages.

Grade: 2

## Autonomous decisions

- `topics/restart.md` pointed at `help closing`; it now names `help cr-path`.
- Two repeats of the card were dropped from the page: "never `-A` or `.`" and "never your edit".
- No CLI line names the new page: the Driver's card does. The card's compaction line is unchanged.
- The list of step names `phase` records is now "Before any other".
- The page still gives the order from the rebase to the `verifier`: `next` has no step for the ordinary rebase or the checks before the first push.

## Known gaps

- `help cr-path` prints 10,833 bytes, above the 7,000-byte ceiling the change was planned with: keeping every protective rule does not fit under it. The size is still to be decided; meanwhile the test holds the page under 10,900 bytes.

<details>
<summary>Details</summary>

## Changes

- `skills/chantier/references/topics/cr-path.md` and `commits.md` (new); seven pages deleted; `topics.json` updated.
- Pointers updated in the Driver, Stack Driver and Release Driver cards, `concepts.md`, `restart.md`, `docs/protective-rules.md` and a docstring.
- Tests pin one phrase per protective rule in the new pages; the scenario's closing check reads `cr-path.md`.

## Human decisions

- Do the remaining card cleanup now.

## Impacts

`help cr-ship`, `help closing` and the five other old names are now unknown topics.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [ ] Local gates at `0e425ae`: None: the PR's CI is the pre-push gate
- [x] Evidence: before at `ad127fd`, after at `0e425ae`
- [x] Review: approved at `0e425ae`
- [x] Verified at `0e425ae`
- [ ] CI green at `0e425ae`

</details>

## Internal references

CR-616 (batch-35).
