# A surface-level Chief of Staff orchestrates per-project orchestrators

The user's idea, parked in P3 on their word (2026-11-21): one Chief of Staff for the planning surface, which only orchestrates the projects' orchestrators (per-project Foremen), with one session per grill. A Fable study (in `intake/`) weighs gains (one place to talk, cross-project priorities, one phone session) against risks (context saturation, per-turn cost, a project blocking others, per-project rules, seats and watchers per project) and recommends measuring first. Not grilled.

## The user's clarification (2026-12-27)

Verbatim: "Ce n’est pas exactement ça. C’est un super chief of staff qui est notifié par la board des éléments important et pilote les autre chief of staff qui chacun pilote leur foreman. Ca fait bcp de chief of staff c’est pour ça que je voulais un autre nom"

So the structure is three levels, not the two the study of 2026-11-21 read:

1. A new role above the projects, **not** named Chief of Staff (working word: "général de surface"). The board notifies it of the important events; it steers the Chiefs of Staff.
2. One Chief of Staff per project, kept as today, each steering its Foreman.
3. The Foreman, its Drivers and workers, unchanged.

Open for the grill: the role's name; which board events are important; what it may order to a Chief of Staff, and what stays the user's (merges, grants).

Wanted for the next batch, at P1 (the user, 2026-12-27).

## Names (the user, 2026-12-27)

Verbatim: "Chief of project ? Parce que c’est lié à un projet. Et on garderait un seul chief of staff pour tout les projets"

So: **one Chief of Staff** for the whole surface (the new top level), and the per-project role of today is renamed **Chief of Project**; each still steers its Foreman. This replaces the "not named Chief of Staff" point above. The exact English name (Chief of Project, Project Lead...) is for the grill.

## Decision on roles and names (the user, 2026-12-27)

This replaces the per-project name above.

- **Chief of Staff**: a new role, multi-project by nature. The user's deputy and entry point: it follows where every project stands and checks the strategic direction. It never grills.
- **Site Manager**: today's `chief-of-staff` role renamed, one per project (backlog, grill, specification, batch launch). The user is not fully convinced by the name; it may still change at the grill.
- **Foreman**: unchanged.

Constraints (the user): no backward compatibility is needed, chantier is still a proof of concept, but the project's existing history must keep working. The user fears a transition with many problems, since the Chief of Staff role changes a lot.

Still open for the grill: may the Chief of Staff launch a batch when asked, or only pass the request to the project's Site Manager; which board events reach it; what stays the user's (merges, grants).

The user (2026-12-27): keep it at P1; the next batch is to be almost entirely this.

## Documentation and diagrams (the user, 2026-12-27)

The documentation and its SVG diagrams are to be updated. One SVG must show how multi-project follow-up works:

- the Chief of Staff at the top, with the overall view, associated for example with the board's multi-project page;
- one Site Manager per project below, able to talk to the other Site Managers.

The user (2026-12-27): today's Chiefs of Staff (the future Site Managers) can already talk to each other; it only has to be made official. So this is to formalise, not to build.

The user (2026-12-27): in the next batch (batch-38), this CR goes last.

## Answers, 2026-12-28

- The multi-project Chief of Staff never launches a batch: it relays the user's orders to the project's Site Manager, who opens and runs it.
- The Board brings it the important events only: blocks, questions waiting for the user, merges to make, end of a batch, budget exceeded.
- Today's per-project Chief of Staff is renamed Site Manager.
