# Number the points to prove; VERIFIED needs a line for each

Every point a specification asks to prove has an id (`C1`, `C2`, ...), and a CR cannot be `VERIFIED` while one of them has no line in `verify.md`.

User's order, 2026-12-23: "ok pour 1, 2, 3 en CR P1" (this is 1 of 3). Not grilled, not specified.

## Today (read at v0.19.0)

- The spec-writer's card asks for "the evidence that proves it", with no id per point.
- The Verifier's card asks for one entry per claim in `verify.md`.
- `verdict <cr> VERIFIED` (`commands/delivery.py`, `_verify_note_gap`) checks only that `verify.md` exists and that its `Head:` line names the head. A point the Verifier forgot is not seen.

## Wanted, as proposed to the user

- The specification numbers its points to prove; `verify.md` answers each by its id.
- `verdict VERIFIED` names the ids that have no line. It guides, it does not trap: a point that cannot be proved is declared `UNVERIFIED` with its reason, as today, and the cards' rules on such claims stay.
- Almost no text added to the cards: a sentence in the spec-writer's and in the Verifier's.

## To settle in the grill

- A specification with no ids (written before, or a CR with no specification): the check should not refuse it.
- Repeat and short passes, whose carried claims keep their earlier SHA.
- Whether the spec-critic also checks that each decision of `02-answers.md` leads to a point.

## Origin

The comparison with AWS Labs' AI-DLC workflows (v2.12.0), which checks the traceability between its artifacts at each phase boundary.
