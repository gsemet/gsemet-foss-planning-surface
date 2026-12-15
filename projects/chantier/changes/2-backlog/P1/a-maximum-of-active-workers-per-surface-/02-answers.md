# Answers

## Q1. What counts as an active worker for the surface's limit?
Answer (2026-12-15): one Driver per slot, the same unit as the project's slots today: one per CR in `working` and one per open QA order. The surface's limit is the sum of the slots held by all the batches of the surface. A Driver's sub-agents (Coder, Inspector, Verifier, long gate) do not count.

## Q2. Where is the surface's limit set, and its default?
Answer (2026-12-15): a limit key in the `chantier.yaml` at the surface's root, editable on the board's Configuration page like `batch.slots`. Not set means no cap, so nothing changes for a surface that does not want one; the shipped defaults file carries no value.

## Q3. How are the free slots shared between projects when the surface is full?
Answer (2026-12-15): least served first. The next free slot goes to the project that holds the fewest active workers relative to its own slots (or has waited longest), among the projects with a CR ready. A project with a large batch cannot starve a smaller one.
