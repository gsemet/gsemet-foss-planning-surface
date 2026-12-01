Short name: `batch-leave`

## Answers

Given by the owner before the grill (2026-12-01), verbatim:

1. « N’importe quelle CR peut sortir du batch sur demande de l’utilisateur, en backlog ou corbeille. On peut même avoir plusieurs CR de release par batch »
2. « Corrige retrouvant la CR, fait dans 32 mais sans test long. Je l'avais grillée je crois cette CR ». Chief of Staff's reading: the change is done now, in batch-32, with its local long gate waived. No grilled and undelivered change request on this subject was found (see `intake/request.md`).

Grill, 2026-12-01:

3. batch-leave-Q1, several release CRs per batch in this change, or only the leave rule: « B. Les deux ». Both are in this change request: any CR can leave, and a batch can hold several release CRs.
4. batch-leave-Q2, may a release CR that already did an irreversible action (a tag pushed, the publication not done) leave: « B. Refusé ». As soon as one irreversible action is done, the release stays in its batch.
5. batch-leave-Q3, the approvals given to a release CR that leaves: « A. Elles tombent ». They are asked again if it comes back to a batch.
6. batch-leave-Q4, the fix CRs of a release CR that leaves: « A. Elles restent ». Each leaves only on the user's request.
7. batch-leave-Q5, which CRs each release waits for when a batch holds several: « Par défaut toutes les autres, l'utilisateur peut donner d'autres instructions ».
8. batch-leave-Q6, releases of one batch one at a time or in parallel: « A. Une à la fois ». In the order they were added.
9. batch-leave-Q7, the grant (autonomous releases, fixes, budget): « A. Par release ». Each release CR has its own approvals and its own grant.
10. batch-leave-Q8, the change request `many-releases-per-batch` (P1): « Corbeille si on a traiter tous les points de l’ancienne CR ». Moved to the trash only if every point of that request is handled here; its words: « Ah met un CR pour chantier: un batch peut avoir autant de release qu'il le souhaite, en P1 » (2026-11-27). Its points: several release CRs per batch; which CRs each waits for (answer 7); the cards and help topics that say one release per batch; the grant and the approvals (answers 5 and 9); how the close treats several releases.
11. batch-leave-Q9, grilled enough, after the full restatement below, with the destination: « A. Oui, batch-32 ». The restatement, shown to the owner in French:
    1. Any change request, release and fix included, can leave a batch on the user's word to `3-ready`, the backlog (P1 to P4) or the trash.
    2. A release that did an irreversible action can no longer leave, the trash included (allowed today).
    3. The approvals given to a release that leaves lapse.
    4. Its fix CRs stay; each leaves only on the user's request.
    5. A batch can hold as many release CRs as the user wants.
    6. By default each release waits for all the other CRs; the user can give other instructions.
    7. Releases run one at a time, in the order they were added. A release never waits for a release added after it, and a CR added after a release has started goes to the next one (the second sentence is the Chief of Staff's reading, accepted with the restatement).
    8. Each release has its own approvals and grant.
    9. The close waits for every release to be finished or gone, like any CR (the Chief of Staff's reading, accepted with the restatement).
    10. The cards and help topics that say "one release" are updated.
    The owner was told the last points cover all of `many-releases-per-batch`, which then goes to the trash.

Spec critic's questions, 2026-12-01:

12. batch-leave-Q10, a release is leaving the batch and its PR gets merged before it has left: « B. Sortie refusée ». The drop of a running release that has an open PR and an active Driver is refused.
13. batch-leave-Q11, which local long gate covers the CRs under a release when CRs are stacked above it: « Par tranche mais l’utilisateur reste libre de donner ses priorités ». Each part under a release has its own top CR, which runs the long gate for that part; the user can instruct otherwise.
14. batch-leave-Q12, may a grant merge a release PR that has open PRs above it in the same stack: « B. Oui ». As asked: the grant merges the release PR and what is under it, and the protective rule is reworded.
15. batch-leave-Q13, the web board draws every release on top: « A. Maintenant ». Corrected in this change request.

Spec critic: yes: it changes the rails of irreversible release actions and the batch's frame (Chief of Staff's judgment, 2026-12-01).
Destination: running batch batch-32.
