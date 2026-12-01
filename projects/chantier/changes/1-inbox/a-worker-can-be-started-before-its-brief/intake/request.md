# A worker can be started before its brief exists

## Origin

From the batch-11 retro of the markdown-okf-schema-studio project on this surface (batch of 2026-11-27 to 2026-12-01, `projects/markdown-okf-schema-studio/changes/4-batch/retro.md` and `events.jsonl`). Filed on the owner's word of 2026-12-01, given in that project's Chief of Staff thread: « Euh du transfert lui les cr quand même ». The owner will grill it with chantier's Chief of Staff. Not grilled.

Priority asked at filing: low (point 7).

## What happened

A Verifier was started before its brief was generated, twice in that batch; each did nothing and another was started with the brief (events, 2026-11-27T13:07:57Z for one).

## Read in the cards (2026-12-01, `b600ec4f`)

`help cr-workers` makes the output of `brief` the worker's prompt. The CLI does not see an agent start: only a hook of the host could refuse a start without it.

## Asked by the retro

The worker's start prompt exists only as the output of the command that writes the brief, and a start without it is refused.