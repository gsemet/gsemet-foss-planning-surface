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
