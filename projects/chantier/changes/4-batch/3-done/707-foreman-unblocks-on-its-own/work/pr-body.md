## Summary

A batch stopped for hours at night: a question form kept messages from the Site Manager, finished changes waited for a shared fix nobody was allowed to add, chained changes waited for CI, and changes needing one more round waited for a grant. This lets the Foreman keep the batch moving while a question waits.

## Deliverables

- Rounds 4 and 5 (`max_rounds` + 2) are given at once, their Coder on the role's `escalation:` model. The "rounds exception" is gone.
- A small fix that blocks delivery: the Foreman asks the Site Manager for one repair change (its yes is `order add --repair`) and, after 20 minutes with no answer, adds it alone (`--asked`). It is placed first in the chain.
- A chained change starts once the one below is approved and verified at its pushed head, without waiting for its CI.
- While a batch runs, the Site Manager asks in text, not with a question form.
- The two steering cards state that a step that delivers the batch and can be undone is decided and reported, not asked. The Foreman may raise the slots by one, then put them back.
- The Site Manager restarts a Chantier Board that is down, as it listened, and says so.

**Board batch page: rounds read out of 5 instead of 3**

Before (`4b79d1d`):

![before](https://github.com/user-attachments/assets/5994d6f6-d50e-4054-97c4-873fbe77b9d7)

After (`9266ed6`):

![after](https://github.com/user-attachments/assets/cd4cca28-6243-4e14-b654-1d219ddacf47)

**Change lifecycle diagram: the round limit**

Before (`4b79d1d`):

![before](https://github.com/user-attachments/assets/9fd4523e-3910-4b40-b22c-fb8a3c886e4f)

After (`9266ed6`):

![after](https://github.com/user-attachments/assets/feb84c20-1ab6-4f95-a86c-0836f85e2e9a)

**Simple lifecycle diagram: the round limit**

Before (`4b79d1d`):

![before](https://github.com/user-attachments/assets/d8e04faa-d19b-418f-833c-766edc8fa158)

After (`9266ed6`):

![after](https://github.com/user-attachments/assets/ed1bdd3a-bb5c-4e26-a2d1-12b7fe9d75f2)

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
- The chained start waits for no CI, but a Driver reads CI before the verification: it gets ahead of a green CI only where CI turns red or is unread after a verdict (a re-run, a carried verdict); otherwise it saves the closing, or the time the one below stays blocked.
- The Board restart rule asks for the last `--host` and `--port`; no command prints them after a clean stop.
- Between the user dropping a verified change and it being cancelled, a chained change can still be taken on the dropped branch.
- Seen in the code, not run: the idle-slot accounting could count as takeable a change that `take` refuses, when the one below carries a departed change.
- `order rounds` below the automatic limit answers `up to <n> rounds` while the limit stays 5.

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

- Confirmed by the user: the Site Manager counts as blocked after 20 minutes with no answer; the repair change for a shared red check goes at the bottom of the stack and is started; a chained change does not wait for the CI below; questions during a batch are asked in text.

## Impacts

- A default batch allows 5 rounds per change; status and the Board read `n/5`.

## Test plan

- [x] New or changed tests (they fail on the previous code)
- [x] Local gates at `9266ed6`: `just scenario` on Windows: pass
- [x] Evidence: before at `4b79d1d`, after at `9266ed6`; the matrix of the model of rounds above `max_rounds` (seven settings) at `9266ed6`, by the real commands
- [x] Review: approved at `9266ed6`
- [x] Verified at `9266ed6`
- [x] CI green at `9266ed6`

</details>

## Internal references

- CR-707, batch-38.
