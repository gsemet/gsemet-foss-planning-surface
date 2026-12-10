# Foreman relay: list the recorded agent ids that are dead

## Origin

From the batch-11 retro of the markdown-okf-schema-studio project on this surface (batch of 2026-11-27 to 2026-12-01, `projects/markdown-okf-schema-studio/changes/4-batch/retro.md` and `events.jsonl`). Filed on the owner's word of 2026-12-01, given in that project's Chief of Staff thread: « Euh du transfert lui les cr quand même ». The owner will grill it with chantier's Chief of Staff. Not grilled.

Priority asked at filing: low (point 4).

## What happened

Foreman n°1 left CR-523's agent id recorded after its Driver ended, so the batch's pause kept CR-523's merged worktree until Foreman n°2 cleared the id and removed it.

## Read in the code (2026-12-01, `b600ec4f`; not run)

- A Foreman's claim (`commands/seat.py`) prints no list of recorded agent ids.
- The pause's cleanup does name the case (`cleanup: <cr> kept: agent <id> still held`, `commands/endpause.py`).

## Asked by the retro

At a Foreman relay the CLI lists the recorded agent ids that are dead and has the new Foreman clear those of merged CRs.