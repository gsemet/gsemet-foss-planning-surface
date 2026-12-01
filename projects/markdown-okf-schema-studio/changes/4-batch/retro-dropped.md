## 2026-12-01: CR-521, CR-522, CR-523 (critic: kept 13, dropped 1)

- Merged into point 1: [chantier] CR-521 round limit: each block asked only for one more round (A-3 to A-8; grants to 4, 5, 6, 7, 8, 10). Fix: after two rounds in a row that end on a new case of the same class, the Driver's hand-back and the ask offer a change of approach or an accepted known gap beside another round.
  - why: the claim is false, the asks already offered other ways out (accept the gap, another approach, drop) and the Chief of Staff chose another round each time; the lesson is about those choices, not the tool.
- Dropped: [project] On Windows the narrow visual tests v04, v05, v15 and v16 fail locally (no PlantUML, Windows include stub) and `just preflight` runs its static stage only. Fix: those tests skip with a stated reason when PlantUML is absent.
  - why: one mention only; the static-only preflight on Windows is how AGENTS.md documents it; no time lost and no ask raised.
