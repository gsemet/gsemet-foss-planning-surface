# Answers

Short name: `native-workers`

The owner's words, 2026-12-03 (French): « Ah oui l'effort doit être réglable dans la config et on peut mettre médium dans les drivers. Pour le texte des cartes oui ce n'est pas normal le but du rework a été de diminuer les cartes lue au démarrage et de profiter au maximum du progressive disclosure et des tools en CLI. Donc on va faire 1 à 5. Pas de run desktop. Mais un eval pour comparer avant après. Il faut vraiment maintenant faire un focus sur les coûts [...] finir chaque batch par un eval qui se concentre sur les couts d'initialisation et de taille des cartes et efficacité générale. » Then, after the restatement: « On spécifie les 8 dans le batch dans un stacks et tu lance un nouvel eval pour vérifier que ça consomme moins. »

The items below without the owner's words are cautious defaults taken for the owner (their standing word « Stop les questions »).

1. native-workers-Q1 (owner): change 3 of the cost study.
2. native-workers-Q2: find first why Drivers started workers as threads (the transcripts of runs 6 and 8); workers are native subagents wherever the host has one. Where a needed setting (a model, an effort) has no native means, the card says which wins, never silently.
3. native-workers-Q3: how Drivers themselves are started is not this CR (see the light-start CR).

The owner's direction for the whole program (2026-12-03): « trouver les leviers pour minimiser les coûts sans perdre en précision. Je peux admettre un temps d'exécution un peu plus long. » A saving that loses precision (verification, review, audit, a rule) is not one; a longer run is acceptable when it costs less.

Spec critic: no, a narrow host-row and card fix
The owner, 2026-12-03: « Non ferme pas le batch. » The eight CRs of that day join batch-33 as a stack, which ends with the cost eval.
Destination: running batch batch-33.
