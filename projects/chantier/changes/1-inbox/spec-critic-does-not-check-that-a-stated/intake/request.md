# Spec critic does not check that a stated behaviour is reachable

## Origin

From the batch-11 retro of the markdown-okf-schema-studio project on this surface (batch of 2026-11-27 to 2026-12-01, `projects/markdown-okf-schema-studio/changes/4-batch/retro.md` and `events.jsonl`). Filed on the owner's word of 2026-12-01, given in that project's Chief of Staff thread: « Euh du transfert lui les cr quand même ». The owner will grill it with chantier's Chief of Staff. Not grilled.

## What happened

CR-522 of that batch, ask A-1: the specification (no script, `preload=none`) contradicted the owner's wish that a video start on a click. It was found only while coding: in Chromium a click on the picture did nothing. The answer added a script and one more round (events, 2026-11-27T13:02 to 13:04Z).

## Read in the cards (2026-12-01, `b600ec4f`)

`skills/chantier/references/spec-critic.md` allows four kinds of finding (intent, inconsistency, claim, bundle). None names a check that each stated behaviour is reachable under the stated constraints.

## Asked by the retro

The Spec critic checks it: one card line. Not code: whether a behaviour is reachable is a judgment on the specification.