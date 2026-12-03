# Answers

Short name: `cost-eval`

The owner's words, 2026-12-03 (French): « Ah oui l'effort doit être réglable dans la config et on peut mettre médium dans les drivers. Pour le texte des cartes oui ce n'est pas normal le but du rework a été de diminuer les cartes lue au démarrage et de profiter au maximum du progressive disclosure et des tools en CLI. Donc on va faire 1 à 5. Pas de run desktop. Mais un eval pour comparer avant après. Il faut vraiment maintenant faire un focus sur les coûts [...] finir chaque batch par un eval qui se concentre sur les couts d'initialisation et de taille des cartes et efficacité générale. » Then, after the restatement: « On spécifie les 8 dans le batch dans un stacks et tu lance un nouvel eval pour vérifier que ça consomme moins. »

The items below without the owner's words are cautious defaults taken for the owner (their standing word « Stop les questions »).

1. cost-eval-Q1: the eval kit prints the cost scorecard of the request from a run's transcripts; the run's report holds it, beside the baseline's figures.
2. cost-eval-Q2: baseline `real-foreman` run 8 (head 58942c0); runs 4 and 7 as further points where their transcripts give the figure. A figure that cannot be computed reads unknown, never estimated. No home path or user name in anything committed.
3. cost-eval-Q3: the project's rule (this repository, not every project that uses the plugin): each chantier batch ends with that eval, before its release; the Chief of Staff plans it in the batch plan and it starts on the owner's go.
4. cost-eval-Q4: the eval is `real-foreman`, stack, on the host of the batch, the frozen 5 CRs, so runs stay comparable. No new campaign.
5. cost-eval-Q5: the scorecard also checks the targets the other CRs of this batch name (their `Done when`). A missed target is reported; it does not by itself fail the run.
6. cost-eval-Q6: first CR of the stack, so the measure exists before the changes it measures.

The owner's direction for the whole program (2026-12-03): « trouver les leviers pour minimiser les coûts sans perdre en précision. Je peux admettre un temps d'exécution un peu plus long. » A saving that loses precision (verification, review, audit, a rule) is not one; a longer run is acceptable when it costs less.

cost-eval-Q7 (from that direction): the scorecard shows the quality verdicts (audit, judge, inspection rounds, NOT VERIFIED) and the wall-clock time beside the cost, so a saving that lost precision is seen.

The writer's questions, 2026-12-03, taken for the owner:
cost-eval-Q8: the Driver's "about 40" model calls is checked as at most 45.
cost-eval-Q9: every closing eval is compared with run 8 (the fixed reference) and, once there is one, with the previous batch's closing eval.
cost-eval-Q10: the characters read are compared with run 7 as the request says (the stricter figure), its stale CLI build said beside it.

The owner, 2026-12-03: « Tant pis pour copilot. Concentre toi sur clôturer ce batch avec tout ça et trouver des solution pour baisser les coûts. »
Spec-critic fixes to apply (next writer run), none touching behaviour:
- Add to the figures the quality verdicts (audit, judge, inspection rounds, NOT VERIFIED) and the wall-clock time (cost-eval-Q7), and an `audit-judge` target for `help-cut`.
- Apply cost-eval-Q8, Q9 and Q10 and remove the questions section.
- The privacy guard exits 1; exit 2 stays for usage errors and an unreadable workspace.
- Count `note`, `phase` and `lease` calls per Driver.
- Per Driver, print the transcript id (never a path) and the record that holds the effort.
- The `light-start` target also accepts the limit written down with its proof.
- A baseline may come from a run that does not count, its audit result recorded in the file; `--save` after a closing eval is due whatever its verdict.
- Name the effort field where the study found it (top level of the assistant record); the dry run stages the T3 Code form and a Claude form without it, which reads unknown.

Spec critic: yes, it fixes how every later cost change is judged and spans the eval kit and the project's rules
The owner, 2026-12-03: « Non ferme pas le batch. » The eight CRs of that day join batch-33 as a stack, which ends with the cost eval.
Destination: running batch batch-33.
