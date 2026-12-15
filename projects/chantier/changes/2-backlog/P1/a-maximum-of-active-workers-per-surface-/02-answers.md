# Answers

## Q1. What counts as an active worker for the surface's limit?
Answer (2026-12-15): one Driver per slot, the same unit as the project's slots today: one per CR in `working` and one per open QA order. The surface's limit is the sum of the slots held by all the batches of the surface. A Driver's sub-agents (Coder, Inspector, Verifier, long gate) do not count.

## Q2. Where is the surface's limit set, and its default?
Answer (2026-12-15): a limit key in the `chantier.yaml` at the surface's root, editable on the board's Configuration page like `batch.slots`. Not set means no cap, so nothing changes for a surface that does not want one; the shipped defaults file carries no value.

## Q3. How are the free slots shared between projects when the surface is full?
Answer (2026-12-15): least served first. The next free slot goes to the project that holds the fewest active workers relative to its own slots (or has waited longest), among the projects with a CR ready. A project with a large batch cannot starve a smaller one.

## Q4. A slot frees; a less-served project has a CR ready but has not taken it; a more-served project asks. What does the CLI do?
Answer (2026-12-15): refuse and reserve. The more-served project's `take` is refused with the reason in plain words (slot reserved for <project>, less served, CR ready). The reservation lapses if the less-served project does not take its CR within a short delay, so a slot is never left empty for nothing.

## Q5. How long does a reservation hold?
Answer (2026-12-15): 3 minutes by default, set by a key in the surface's `chantier.yaml` (and the Configuration page) like the limit itself. After that the slot goes to the next project by the Q3 rule.

## Q6. What happens to a running batch when the surface's limit is lowered below the workers running?
Answer (2026-12-15): the running Drivers finish; nothing is stopped or interrupted. While the surface holds more workers than its limit, every `take` is refused with the reason, and the load falls at each hand-back. The UI says the surface is above its limit (for example "5 running, limit 3").

## Q7. Where must a blockage be said in plain words?
Answer (2026-12-15): the CLI first, as much as possible. The CLI gives the clear instructions: the reason a slot is not filled and what to do, in `status`, `next` and the refusal of `take`. The board shows those same words (one source), per project and per CR, rather than words of its own.

## Q8. How does a waiting project learn that a surface slot freed?
Answer (2026-12-15): by its watcher. When a surface slot frees, a journal line wakes the project entitled to it (the least served with a CR ready); the other projects are not woken for nothing.

## Q9. Way out of a refusal for an urgent case
Answer (2026-12-15): only raising the limit. No per-CR exception, no exempt kind: a release, a QA order and a fix all count. The refusal says: surface full (n/limit), wait for a hand-back, or the user raises the surface's limit.

## Restatement validated (2026-12-15)
The user confirmed the full restatement (Q1 to Q9). Overlap named: CR 638 `timeline-show-project-slots-and-surface` (in 4-batch/1-pending) shows "Surface slots" and reads the limit this CR creates; it must land after this CR or read an absent limit as "no cap".

Destination: running batch (batch-36)

## Spec-writer's open questions (answered 2026-12-15)

### Q10. When a reservation lapses, who tells the next project?
Answer: no one, and no new reservation. After the lapse the slot is no longer reserved: the first `take` the Q3 ranking allows takes it. Nobody is woken; the next project sees it at its next `next`, `status` or heartbeat. The forge hub gets no new duty.

### Q11. "Or has waited longest" (Q3)
Answer: a tie-break only. The ranking is held slots over own slots, lowest first; on a tie, the project whose last `take` is the oldest (else whose batch started first) goes first.

### Q12. CR 638's Surface line (workers of the surface over time)
Answer: the computation goes in THIS CR, not in CR 638 or a later CR. This CR therefore also computes the surface's workers over time that CR 638's `timeline.slots.surface` needs (its `capped`, `held_back`), from the projects' events, and CR 638 only draws it. The spec must say so and name CR 638's own specification as the shape to deliver.
