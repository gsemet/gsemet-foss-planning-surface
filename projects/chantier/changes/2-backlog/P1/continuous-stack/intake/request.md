# Two ways to deliver a stack: continuous-stack and final

The owner, 2026-12-04, after batch-33 (verbatim): « Oui il y a deux mode pour le mode stack:
partiel et final. Par exemple sur une nuit on préférera final, mais en journée quand je reviens te
voir si 3 pr sur 7 sont déjà stacker j’aime bien les merger. C’est un autre mode que stack and
fait, on va l’appelé continuous-stack. Met dans la CR pour la prochaine fois, en P1. »

Wanted: a stack batch can be delivered in one of two ways.

- `continuous-stack`: as soon as the bottom of the stack is mergeable (say 3 PRs of 7), the owner
  is asked to merge that part, and the batch goes on with the rest. For the day, when the owner
  comes back and likes to merge what is already there.
- final: one ask only, when the whole stack is complete. For a night for instance.

For the grill: the name of the final mode (« stack and fait » read as "stack and final"), the
default, how the mode is chosen and changed during a batch, and what `status` shows in each.

Material:

- batch-33 retro (2026-12-04): the owner had ordered one whole stack and was asked partial stacks
  four times first (A-22 to A-25). This point belongs here (the final mode).
- Inbox `ready-crs-sit-in-draft-with-no-ask-parti`: ready CRs left with no partial-stack ask. It
  looks like the `continuous-stack` side of the same subject.
- Today's rules: `help stack-asks`, `help stack-deliver` (`deliver by <time>`).

## Evidence from the batch-33 retro (2026-12-04)

The owner's order named one whole stack ready to merge; it was asked as partial stacks four times before it was complete (A-22 to A-25), then complete twice after take-backs (A-26, A-27). In the final mode, `next` should hold the partial stack-ready ask (events.jsonl 3833, 3904, 3991, 4093).
