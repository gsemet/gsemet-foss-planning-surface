## Summary

`chantier help` lists a name for every page set an agent can read. Ten of those names added nothing: each one only printed, in one block, pages that other names already print on their own (`steering` alone printed 25 pages). An agent that asked for one of them read several themes at once, and the list of names was longer than it needed to be. This removes the ten names, makes `refused-push` and `stack` print only their own pages, points every card that named a removed name at the page that fits, and adds a test that keeps a name with no text of its own from coming back.

## Deliverables

The help index goes from 202 to 192 names. No page text moves and no page is deleted: each removed name's pages stay, printed by the names that already printed them.

| removed name | its pages are still printed by |
|---|---|
| `trouble` | `trouble-worker`, `trouble-remote`, `trouble-gate`, `trouble-git` |
| `release` | `release-take`, `release-tag` |
| `stack-run` | `stack-asks`, `stack-ends`, `stack-drop` |
| `grill` | `grill-series`, `grill-options`, `grill-backlog`, `grill-restate`, `grill-specify`, `grill-critic`, `grill-critic-steps`, `where-cr-goes`, `writer` |
| `batch-start` | `trials`, `batch-plan`, `batch-plan-show`, `batch-plan-mode`, `batch-plan-cut`, `foreman-start` |
| `steering` | `steering-reports`, `order-verbs`, `order-drop`, `driver-question`, `chain-conflict`, `rounds-exception`, `watcher-events`, `watcher-lines`, the `refused-push-*` and `refused-rebase-*` names of the Chief of Staff |
| `ready-to-merge` (the topic; the ask word stays) | `merge-words`, `merge-gaps`, `merge-recorded`, `merge-series-stack`, `merge-stack-ready`, `stack-changes-chief` |
| `batch-end` | `batch-pause`, `retro-route`, `retro-route-chantier`, `batch-close`, `batch-close-stopped`, `recovery` |
| `direct` | `direct-mode`, `direct-mode-epoch`, `direct-mode-accept` |
| `release-procedure` | `release-chief`, `release-chief-approve`, `release-chief-auto`, `release-chief-after` |

Two names stay but now print only their own pages:

```text
help refused-push  before: refused-push, refused-push-answer, refused-push-steering,
                           refused-push-judgement, refused-push-gate, refused-push-route, refused-push-run
                   after:  refused-push, refused-push-steering
help stack         before: stack, stack-outside
                   after:  stack
```

Choices: the "Rare cases" list of the three Driver cards names the four `trouble-*` names, each with its share of the old words (a Driver needs one of the four, not all). Every other pointer to a removed name names the single page that fits (`trouble-gate`, `trouble-remote`, `trouble-worker`, `direct-mode`, `stack-asks`). The 22 names that hold a page of their own and also print other names' pages are left as they are.

## Blast radius

Grade: 2. Shared cards and the help index change, and any session that still holds an old brief naming `help trouble`, `help direct` or `help steering` now gets `no topic …`. Revert restores the names.

## Autonomous decisions

- None beyond the specification: a re-check of the ten names at the base found no other name that adds no text and no table name that holds a text of its own.

## Known gaps

- None.

<details>
<summary>Details</summary>

## Changes

- `references/topics.json`: the ten names removed; `refused-push` and `stack` list only their own pages.
- Pointers: the line naming `help trouble` in `cr-driver.md`, the "Rare cases" lists of `cr-driver.md`, `release-driver.md` and `stack-driver.md`, `foreman.md`, and the pages `ci`, `ci-beside-gate`, `cr-prompt`, `release-ship`, `stack-deliver` under `references/topics/`.
- `docs/protective-rules.md` needed no line change: no line names a removed name as a home, and every quoted span still reads word for word in the files edited here.
- Tests (`tests/test_help_topics.py`): new `test_every_topic_holds_a_text_of_its_own`, which fails and names a topic and the topics that cover it when a name only prints other names' pages; the pointer test now also reads the backticked names of each card's "Rare cases" list. The brief byte ceilings are unchanged and met.

## Impacts

Agents that ask `chantier help` see 192 names instead of 202 and read one theme per name. No visual change.

## Test plan

- [x] New or changed tests (they fail on the previous code): `test_every_topic_holds_a_text_of_its_own` and the extended pointer test; run against the base's cards they report the ten names and the old pointers.
- [x] Local gates at `0830cbb` (carried from `f3b6652`: clean rebase, identical patch): `just check`: pass (2995 passed, 19 skipped); after the rebase `test_help_topics.py`, `test_card_homes.py`, `test_brief_bytes.py`: 57 passed
- [x] Evidence at `0830cbb` (verified): `chantier help` first line `topics: 202` before, `topics: 192` after; `chantier help <removed name>` answers `no topic <name>`; `help refused-push` and `help stack` print only the pages above.
- [x] Review: approved at `0830cbb` (carried from `f3b6652`)
- [x] Verified at `0830cbb`
- [x] CI green at `0830cbb`: `just check` on ubuntu, macos and windows, `just scenario` and `just eval-dry-run` on ubuntu, all pass

## Internal references

CR-518 cards-delete-aggregate-topics (batch-33, stacked on CR-516 and CR-517).

`brief-bytes` before (at the base) and after (claude host, bytes of the ceiling): cr-driver 11106 → 11170 of 11200; release-driver 10512 → 10571 of 10600; stack-driver 10326 → 10385 of 10400; foreman 23834 → 23839 of 23900.

</details>
