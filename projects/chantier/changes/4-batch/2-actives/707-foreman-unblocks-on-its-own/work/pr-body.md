## Summary

A batch stopped for hours at night: a question form kept messages from the Site Manager, finished changes waited for a shared fix nobody was allowed to add, chained changes waited for CI, and changes needing one more round waited for a grant. This lets the Foreman keep the batch moving while a question waits.

## Deliverables

- Rounds 4 and 5 (`max_rounds` + 2) are given at once, their Coder on the role's `escalation:` model. The "rounds exception" is gone.
- A small fix that blocks delivery: the Foreman asks for one repair change (`order add --repair`) and, after 20 minutes with no answer, adds it alone (`--asked`). It is placed first in the chain.
- A chained change starts once the one below is approved and verified at its pushed head, without waiting for its CI.
- While a batch runs, the Site Manager asks in text, not with a question form.
- The two steering cards state that a step that delivers the batch and can be undone is decided and reported, not asked. The Foreman may raise the slots by one, then put them back.

## Blast radius

- **2**: shared code (rails, takeable grounds, orders, cards); a `git revert` restores the previous behaviour.

Grade: 2

## Autonomous decisions

- `--asked` must name the repair ask of that same change folder, not any old ask.
- The Inspector's approval note is read after the latest round; the pushed head is bound through the verdict, since the note names the commit before it.
- The Foreman's own `order slots` is accepted only to raise by one, or to put back the number before its own raise.
- A not yet started change with no PR is not used as a stacked base.

## Known gaps

- The CLI does not refuse an own repair add after the Site Manager's "no" (an order note); the card says to abide by it. The add checks no budget; `take` does.
- With no `escalation:` line, `round` still says the Coder starts on that line; the rule then gives the ordinary model and a note.
- The pictures of `docs/views.md` still show rounds as `1/3`.
- A chained start fires only when CI turns red or is unread after a verdict (a re-run, a carried verdict, or during the closing), since CI is read before the verification.
- The Board restart rule asks for the last `--host` and `--port`; no command prints them after a clean stop.

<details>
<summary>Details</summary>

## Changes

- Limit and escalation line: `core/rounds.py`, `rails_round.py`.
- Repair order and own orders: `core/repair.py`, `commands/orders_own.py`, `declare/orders.py`, `status/due.py`.
- Chained start: `rails_proven.py`, with every reader of the wait fed the same fact.
- Site Manager role list: `board` added, since the card now runs it.
- Cards: new topic `repair-cr`, `rounds-exception` removed, `foreman` and `site-manager` condensed: `foreman.md` 1066 words before and after, together with `site-manager.md` 2701 before, 2683 after.

## Human decisions

- Rounds 4 and 5 at once on the escalation model; past the fifth the grant stays the user's.
- The Foreman decides alone what only unblocks work, asking the Site Manager first; merging, publishing, dropping and deleting stay the user's.
- Never stop for a minor decision: push each PR as far as it can go without asking.

## Impacts

- A default batch allows 5 rounds per change; status and the Board read `n/5`.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `ee65cff`: `just scenario` on Windows: pass; `just check-changed` on the code: pass
- [x] Evidence: the matrix of the model of rounds above `max_rounds` (seven settings) at `ef1440e`, by the real commands
- [x] Review: approved at `ee65cff`
- [ ] Verified at `ee65cff`
- [ ] CI green at `ee65cff`

</details>

## Internal references

- CR-707, batch-38.
