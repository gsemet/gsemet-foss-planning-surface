# A Coder can end its round while its background check still runs

## Origin

From the batch-11 retro of the markdown-okf-schema-studio project on this surface (batch of 2026-11-27 to 2026-12-01, `projects/markdown-okf-schema-studio/changes/4-batch/retro.md` and `events.jsonl`). Filed on the owner's word of 2026-12-01, given in that project's Chief of Staff thread: « Euh du transfert lui les cr quand même ». The owner will grill it with chantier's Chief of Staff. Not grilled.

## What happened

CR-521 of that batch: the round 5 coder handed back while its background `just check` still ran, with no `Round`, `Notes`, `Gate` or `Open` line. The check's log stops mid-run and no gate process ran; the Driver was restarted (events, 2026-12-01T09:45:53Z).

## Read in the cards (2026-12-01, `b600ec4f`)

- The rule exists in `help worker-shell`: no `sleep` and no background shell.
- `references/coder.md` does not state it itself (`references/review-step.md` does).
- The CLI does not see a worker's end.

## Asked by the retro

A worker's end is refused while its background command runs. A way to grill: the line in the Coder's card, and the guard refusing a worker's background command.