# Answers

Short name: `bookkeeping`

The owner's words, 2026-12-03 (French): « Ah oui l'effort doit être réglable dans la config et on peut mettre médium dans les drivers. Pour le texte des cartes oui ce n'est pas normal le but du rework a été de diminuer les cartes lue au démarrage et de profiter au maximum du progressive disclosure et des tools en CLI. Donc on va faire 1 à 5. Pas de run desktop. Mais un eval pour comparer avant après. Il faut vraiment maintenant faire un focus sur les coûts [...] finir chaque batch par un eval qui se concentre sur les couts d'initialisation et de taille des cartes et efficacité générale. » Then, after the restatement: « On spécifie les 8 dans le batch dans un stacks et tu lance un nouvel eval pour vérifier que ça consomme moins. »

The items below without the owner's words are cautious defaults taken for the owner (their standing word « Stop les questions »).

1. bookkeeping-Q1 (owner): change 5 of the cost study, fewer bookkeeping calls.
2. bookkeeping-Q2: the record keeps the same facts; the board, `status`, `cost` and the eval audit read them as before.
3. bookkeeping-Q3: fold into commands that already run; no new command unless the study's figures show it saves calls. No safety check of the lease is weakened.
4. bookkeeping-Q4: applies to every Driver role that makes these calls, measured on the CR Driver.

The owner's direction for the whole program (2026-12-03): « trouver les leviers pour minimiser les coûts sans perdre en précision. Je peux admettre un temps d'exécution un peu plus long. » A saving that loses precision (verification, review, audit, a rule) is not one; a longer run is acceptable when it costs less.

The writer's questions, 2026-12-03, taken for the owner:
bookkeeping-Q5: `gate` records the phase when the run is queued, as specified.
bookkeeping-Q6: `verdict` stays unchanged.

The spec critic, 2026-12-03, its questions taken for the owner:
bookkeeping-Q7: the QA driver keeps "renew at each wake" (its only context reading); the CR, release and stack Drivers change as specified.
bookkeeping-Q8: `push` records `pr` once the lease claim passes, before git runs, as the Driver records it today.
Spec-critic fixes to apply (next writer run):
- The `gate` line in `cr-prompt.md` and `cr-ship.md` always carries `--lease <n>`; a test checks it.
- Say the stack order: this CR sits above `cut-what-agents-read-help-text-and-help-`, which edits the same `cr-driver.md` line; give the card's size on top of that version.
- Drop the host-row bullet that points at no text, or name the row.

Spec critic: yes, CLI behaviour and the lease
The owner, 2026-12-03: « Non ferme pas le batch. » The eight CRs of that day join batch-33 as a stack, which ends with the cost eval.
Destination: running batch batch-33.
