# Any CR can leave a batch on the user's word, release CRs too

## The owner's words (2026-12-01), verbatim

About CR-524, the release CR of batch-32, that `order drop` refuses to send anywhere but the trash:

« Pourquoi elle ne peut pas retourner en ready ? C'est un chemin autorisé normalement cette capacité a été faite (elle est tjs en backlog ?) »

« Corrige retrouvant la CR, fait dans 32 mais sans test long. Je l'avais grillée je crois cette CR »

« N’importe quelle CR peut sortir du batch sur demande de l’utilisateur, en backlog ou corbeille. On peut même avoir plusieurs CR de release par batch »

## What happened

`chantier order drop <cr> --note <folder>` refuses a release CR or a fix CR for any destination but the trash (`commands/orders_drop.py`): `<cr> is a release CR: it leaves the batch only to the trash (--note trash)`.

## What was looked up (2026-12-01)

- The refusal comes from CR-397 (`order-drop-asks-where-the-cr-goes-trash`), answer 5, listed under "Spec-critic findings (settled by the Chief of Staff, 2026-11-20, the user asks no questions)". No reason is written there.
- CR-428 (`drop-to-next-batch`) added `3-ready` as a destination and kept that refusal unchanged. Its answer drop-to-next-batch-Q2 holds the owner's « On peut remettre en inbox ou en backlog ou en ready ou à la poubelle dans tous les cas, si l'utilisateur le décide. », corrected by Q3 (never the inbox at the drop). The question was about started and not started CRs; the release CR was not named.
- No open change request was found, grilled or not, that lifts the refusal.
- Several release CRs per batch is asked by `2-backlog/P1/many-releases-per-batch` (filed 2026-11-27, request only, not grilled).
