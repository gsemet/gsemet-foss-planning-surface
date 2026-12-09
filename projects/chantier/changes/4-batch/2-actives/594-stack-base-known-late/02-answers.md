# Answers

- 2026-12-08, the user chose this item to be specified tonight for batch-34 ("Corps de PR, Fausse alerte C9, Base de stack, Test instable"), after a retro critic kept it. The filed request (`intake/request.md`) is the scope. The user was not grilled on details: put any question of behaviour or scope under Open questions rather than deciding it; implementation detail is yours.
- The user's standing preference (2026-12-08): "il faut guider l agent pas trop le contraindre" (guide the agent, do not constrain it too much: prefer a printed line to a new refusal or card rule).

- Open question 1 (`gate` off the chain), 2026-12-08: "Tourner et le dire". As written.
- Open question 2 (series batches), 2026-12-08: "Stack seulement". As written.

- Open question 3 (ready-made rebase message at `stack <crs>`), 2026-12-08: "Oui, afficher". This changes the specification: a printed line that guides, no refusal.

## Answers to the spec critic's behaviour findings (2026-12-08)

- A CR that `stack` has not placed yet: "Le dire". Print `chain base:` only for a CR placed or with a live start branch; for any other say `not placed yet: the base may change`, and the Goal states that the first half of the request holds only for a placed CR.
- `off chain:` read in the middle of a round: "À son étape rebase". The Driver rebases once the round is committed, as `next` advises; the card says only what the line means and adds it to the cases that allow a rebase (not "act on it at once").

## Spec-critic fixes for the writer (apply each, or say why not)

3. Part 3: `chain base:` is the place's ref alone, with no forge read and no `; PR on` tail (`_base_of` in `commands/facts.py` reads the forge, and AGENTS.md does not name `phase` as a forge caller).
4. Part 4: the `next` step needs a third wording for an unreadable head (fetch, not rebase); add it to Evidence 7.
5. Parts 1 and Evidence 2 and 8: say which failure is which: the recorded head absent from the clone prints the third line; any other git or journal error prints none.
6. Part 5 `cr-ship.md`: name CR-588 `ci-is-the-gate` and CR-587 `worker-dry-run` as editing that bullet, and word the edit as one added clause that holds with or without theirs.
7. Either the `off chain:` line names its help topic and that topic's trigger in `references/topics.json` gains it, or drop the card line because the printed line is self-sufficient.
8. Name the inbox item `take-prints-the-old-worktree-base-after-` under Out of scope, and make Evidence 6 check the ref after a reorder against the recorded order.

## Part 5 relay (2026-12-08, settled by the Chief of Staff, an agents' wiring detail)

Keep as written: the line says `send to the steering session: ...` and the `stack-restack` card has the
stack driver pass it on.
