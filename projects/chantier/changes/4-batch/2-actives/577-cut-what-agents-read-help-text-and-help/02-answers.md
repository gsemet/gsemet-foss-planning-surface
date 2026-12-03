# Answers

Short name: `help-cut`

The owner's words, 2026-12-03 (French): « Ah oui l'effort doit être réglable dans la config et on peut mettre médium dans les drivers. Pour le texte des cartes oui ce n'est pas normal le but du rework a été de diminuer les cartes lue au démarrage et de profiter au maximum du progressive disclosure et des tools en CLI. Donc on va faire 1 à 5. Pas de run desktop. Mais un eval pour comparer avant après. Il faut vraiment maintenant faire un focus sur les coûts [...] finir chaque batch par un eval qui se concentre sur les couts d'initialisation et de taille des cartes et efficacité générale. » Then, after the restatement: « On spécifie les 8 dans le batch dans un stacks et tu lance un nouvel eval pour vérifier que ça consomme moins. »

The items below without the owner's words are cautious defaults taken for the owner (their standing word « Stop les questions »).

1. help-cut-Q1 (owner): this much card text is not normal; fewer cards read at start, progressive disclosure and the CLI's tools used to the full.
2. help-cut-Q2: what an agent reads must go down, not move: no role's start text grows. Putting a topic in a brief is allowed only when the role's start text still does not grow.
3. help-cut-Q3: no rule is dropped silently: a rule cut from a topic is either said by the CLI at the moment it matters, enforced by a CLI refusal, or listed in the PR as removed with why.
4. help-cut-Q4: the targets of the request are measured by the cost eval on its 5 CRs; the eval's audit and judge must not get worse.

The owner's direction for the whole program (2026-12-03): « trouver les leviers pour minimiser les coûts sans perdre en précision. Je peux admettre un temps d'exécution un peu plus long. » A saving that loses precision (verification, review, audit, a rule) is not one; a longer run is acceptable when it costs less.

The writer's questions, 2026-12-03, taken for the owner:
help-cut-Q5: yes, a guard so the saving is not lost again: a test holds each help topic's size at the head as its cap, so none grows without that figure being changed in the same PR.
help-cut-Q6: "help requests under 60" counts `help` calls and `--help` calls together (297 in run 8).
help-cut-Q7: `inspector-audit` may move into the inspector's card, only if that card's start text does not grow overall and no check of the audit is lost.

The spec critic, 2026-12-03, its questions taken for the owner:
help-cut-Q8: as Q5 says: one test with a figure for every topic of `topics.json`, at its size at this CR's head.
help-cut-Q9: one CR, not split (a second CR costs another Driver and its checks); this specification lists run 8's usage-error forms now, each with its count and what happens to it, before any coding.
Spec-critic fixes to apply (next writer run):
- The destination is the running batch batch-33, one stack with the other seven CRs of that day, ending with the cost eval.
- Remove the questions section; cite help-cut-Q6 and Q7 where they apply; remove the out-of-scope line on a general cap.
- Full test paths: `skills/chantier/scripts/cli/tests/...`.

Spec critic: yes, role contracts and CLI behaviour across all roles
The owner, 2026-12-03: « Non ferme pas le batch. » The eight CRs of that day join batch-33 as a stack, which ends with the cost eval.
Destination: running batch batch-33.
