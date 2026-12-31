# Grill answers

## 2026-12-31

The user, to the Chief of Staff, about this change request: "Met la dans le batch tout de suite" (put it in the batch right now).

The user, relayed by the surface Chief of Staff the same day: "Ok on fait ça. Fait faire à chantier on release et on met à jour tout. Il faut débloquer et livrer tout ajouhdui". The direction (the Foreman decides alone, to deliver the most change requests) is approved.

## Points the user has not answered: the Chief of Staff's defaults, to be confirmed by the user

The user was shown none of these before asking for the change request to join the batch. Each is the recommended answer, the narrow one.

- Extra rounds: the Foreman may grant, alone, up to the batch's `max_rounds` + 2 (the cap the rounds exception already has), for a small defect that the hand-back identifies with its fix. Beyond that the grant stays the user's.
- Shared red check: when the same check is red on several pull requests for a cause outside their code, the Foreman files the repair change request, puts it at the bottom of the stack and starts it, and says so to the user.
- Chained start: a chained change request may start once the one below is approved by the Inspector and verified at its pushed head, without waiting for its CI. A red CI below is handled by the restack as today.
- Questions during a batch: the Chief of Staff asks in text, never with a form that keeps messages from reaching it.
- Out: the alert after 30 minutes with no Driver (`2-backlog/P3/night-watch-independent`).
- Unchanged: merging, publishing, dropping and deleting stay the user's.

Destination: running batch batch-38.
