# Grill answers

## 2026-12-31

The user, to the Chief of Staff, about this change request: "Met la dans le batch tout de suite" (put it in the batch right now).

The user, relayed by the surface Chief of Staff the same day: "Ok on fait ça. Fait faire à chantier on release et on met à jour tout. Il faut débloquer et livrer tout ajouhdui". The direction (the Foreman decides alone, to deliver the most change requests) is approved.

The user, to the Chief of Staff, the same day, verbatim (dictated; where it says "staff" it means the Chief of Staff):

> Le but de se découpage entre Forman et chief of staff, c’est d’avoir c’est d’être là c’est d’avoir la garantie que l’un ne sera pas bloqué stupidement. Donc si le Forman voit que pour une décision triviale comme ça, le Chief staff est bloqué, il doit pouvoir prendre sa décision autonome en autonomie et livrer les son but aux Forman c’est de livrer tout ce qui est demandé dans le patch le plus rapidement possible, il a le droit de prendre un certain nombre de décision exactement comme celle qui ont bloqué cette nuit, voilà si il y a une petite serre de mises à jour de fixe de sécurité, si il y a une petite des petits filles à faire qui ont été trouvé, il peut le demander au chef of star, et s’il voit que le staff est bloqué, il prend la décision en autonomie de faire une implémentation pour débloquer et livrer

What it says: the split between Foreman and Chief of Staff is there so that one is never stupidly blocked by the other. The Foreman's goal is to deliver everything asked of the batch as fast as possible. For a trivial decision (a small security update, a small fix that was found, the decisions that blocked the night of batch-16) it asks the Chief of Staff, and when it sees the Chief of Staff is blocked it decides alone and has the change implemented to unblock and deliver. This ranks above the defaults below where they differ: asking the Chief of Staff comes first.

The user, the same day, on the rounds, verbatim:

> Pareil sur les rounds, les trois ou quatre rounds où ils sont bloqués, ça me ça me gonfle. Normalement, il devrait y avoir une promotion en quatrième round opus, vérifierie que ça a été fait. Et si ça n'a pas été fait, fais en sorte que ce soit toujours fait avec un quatrième ou un cinquième round opus au lieu de rester bloqué.

What it says: a change request never waits for the user for lack of rounds up to the fifth. The 4th and 5th rounds are given at once, on the escalation model (Opus), with no question, whatever the defect. This replaces the "small identified defect" condition of the first default below. Past the fifth round the grant stays the user's.

Checked on 2026-12-31: on CR-705 rounds 4 and 5 did run their Coder on `claude-opus-5-6` (rounds 1 to 3 mostly on `claude-sonnet-5-6`), but each waited for the user's grant first.

## Points the user has not answered: the Chief of Staff's defaults, to be confirmed by the user

The user was shown none of these before asking for the change request to join the batch. Each is the recommended answer, the narrow one.

- Extra rounds: the Foreman may grant, alone, up to the batch's `max_rounds` + 2 (the cap the rounds exception already has), for a small defect that the hand-back identifies with its fix. Beyond that the grant stays the user's.
- Shared red check: when the same check is red on several pull requests for a cause outside their code, the Foreman files the repair change request, puts it at the bottom of the stack and starts it, and says so to the user.
- Chained start: a chained change request may start once the one below is approved by the Inspector and verified at its pushed head, without waiting for its CI. A red CI below is handled by the restack as today.
- Questions during a batch: the Chief of Staff asks in text, never with a form that keeps messages from reaching it.
- Out: the alert after 30 minutes with no Driver (`2-backlog/P3/night-watch-independent`).
- Unchanged: merging, publishing, dropping and deleting stay the user's.

Destination: running batch batch-38.

## Confirmed by the user, 2026-12-31

Shown the six behaviour choices (Chief of Staff blocked after 20 minutes without an answer; 4th and 5th rounds on Opus with no question; repair change request for a shared red check, at the bottom of the stack, started; chained start without waiting for the CI below; questions in text during a batch; merge, publish, drop and delete stay the user's), the user answered: "Oui à tout".

## Added by the user, 2026-12-31

Verbatim:

> Il faut vraiment que tu renforces ça dans chantier: arrête de t arrêter pour un rien, je suis le maître du mergé, il faut avancer et finaliser les PR au maximum sans m emmerder

See the specification, "Never stop for a minor decision".
