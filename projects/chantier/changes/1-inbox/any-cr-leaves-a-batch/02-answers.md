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
