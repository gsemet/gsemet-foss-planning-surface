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

Second series, 2026-12-01:

16. batch-leave-Q14, a release that did an irreversible action and can never finish blocks the close of its batch, hence any new batch of the project; is there a way out: « A. Abandon ». As asked: on the user's explicit word it is declared abandoned; it stays in the batch with the actions already done listed, and the batch can close.
17. batch-leave-Q15, the Chief of Staff's answers to the specification's eight open questions: « A. Oui, les 8 ». As shown:
    1. Irreversible action: a release `go` that was answered (the merge included), the release PR recorded merged, or the publication declared, even if the action then failed. A fix CR's merge does not count.
    2. They lapse with the release: unused approvals, the procedure confirmation, the grant and its counter.
    3. A CR added after a release started, with no later release: accepted; the next release added takes it.
    4. While the earlier release runs, that CR's ready line says not to merge; a merge the user made is still recorded.
    5. What a release waits for is changed with `order after`, while it has not started.
    6. A fix CR whose release left becomes an ordinary CR, merged by the user; it is that release's fix again if the release comes back.
    7. A former release CR comes back to a batch only as a release.
    8. Each release has its own budget amount (it and its fixes); the batch's budget still stops everything.
    Shown with them, as the Chief of Staff's statement: in a series batch, a CR placed above a release starts when that release is handed back ready.
18. batch-leave-Q16, confirmation of answer 14 (a grant merging the release PR and what is under it): « Ah, je vois. Dans ce cas le Grant ne couvre que la CR de release et de ses fix directe. Donc il faut dire à l’utilisateur que la stack doit être mergee par lui même. Il peut merger toute la stack sauf la cr de release (par exemple si elle est en draft) et le driver pourra merger la release tout seul s’il est autorisé ». Chief of Staff's reading:
    - This replaces answer 14's « and what is under it »: a grant covers only the release CR and its direct fix CRs. It never merges another CR's PR, so the protective rule that no grant lets a session merge other change requests' PRs stays.
    - The user is told that they merge the stack under the release themselves: all of it except the release (for example because the release PR is a draft, which the owner gave as an example).
    - Then the release driver merges the release PR alone, if the grant allows it.
    - Kept from answer 14: open PRs above the release do not stop the grant from merging it.

Third series, 2026-12-01:

19. batch-leave-Q17, who merges a release allowed by a grant: « A. L'agent pilote ». The session that steers the batch (the Foreman, or the Chief of Staff in direct mode) merges it, as today, after the release driver hands back: no further action from the user, and no new right for a Driver. This is how « le driver pourra merger la release tout seul » of answer 18 applies.
20. batch-leave-Q18, what is left to run under the waiver "one long gate on the top PR of the stack" when the stack holds several releases: « A. Un par tranche ». A long gate stays on the top of each part under a release, so no release is published untested.
21. batch-leave-Q19, abandoning a release: « A. Oui, tout ». As proposed:
    1. Refused while a Driver holds it: the Driver hands back first.
    2. Its approvals and its grant lapse.
    3. The next release may then run.
    4. Its open fix CRs become ordinary CRs, merged by the user.
    5. Its open PR is closed; the branch and the worktree are kept.
    6. Its unmerged changes are removed from the CRs stacked above it before those can be merged.
22. batch-leave-Q20, five rules: « A. Oui, les 5 ». As proposed:
    1. A grant needs a budget: the release's own amount or the batch's budget, either is enough.
    2. After the user replaces the list of what a release waits for, CRs added later still join it (the user can remove them).
    3. While a release runs, "do not merge" also applies to a CR the user removed from its waits.
    4. When the release finishes, the CRs held back are proposed to the user again for merge.
    5. When a change would put a CR both under and over a release: the removal is refused; an arriving CR follows its dependency and is not added to that release's waits.

Fourth series, 2026-12-01 (two cases the specification writer found):

23. batch-leave-Q21, the user changes by hand what a queued CR waits for (`order after`) so that it would be both under and over a release: « A. Refusé ». Refused, as the removal of answer 22.5.
24. batch-leave-Q22, a release leaves the batch while CRs are stacked on it, its unmerged changes still in them: « A. Bloquer ». As shown: treated as an abandonment (answer 21.6): those CRs cannot be merged until the changes are removed. The same problem for other CRs that leave a batch goes to a separate change request.

Approval of the final specification, 2026-12-01:

25. batch-leave-Q23, approval of the final specification, to run it in batch-32: « A. Oui, batch-32 ».
26. batch-leave-Q24, the change request has grown since the waiver of answer 2, and running batches read this code as soon as it is merged; is the local Windows long gate still waived: « B. Sans test long ». As shown: waived as asked; a follow-up change request runs it on main after the merge.

Spec critic: yes: it changes the rails of irreversible release actions and the batch's frame (Chief of Staff's judgment, 2026-12-01).
Destination: running batch batch-32.
