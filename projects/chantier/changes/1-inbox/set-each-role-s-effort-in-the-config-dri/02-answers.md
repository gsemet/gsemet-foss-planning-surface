# Answers

Short name: `effort`

The owner's words, 2026-12-03 (French): « Ah oui l'effort doit être réglable dans la config et on peut mettre médium dans les drivers. Pour le texte des cartes oui ce n'est pas normal le but du rework a été de diminuer les cartes lue au démarrage et de profiter au maximum du progressive disclosure et des tools en CLI. Donc on va faire 1 à 5. Pas de run desktop. Mais un eval pour comparer avant après. Il faut vraiment maintenant faire un focus sur les coûts [...] finir chaque batch par un eval qui se concentre sur les couts d'initialisation et de taille des cartes et efficacité générale. » Then, after the restatement: « On spécifie les 8 dans le batch dans un stacks et tu lance un nouvel eval pour vérifier que ça consomme moins. »

The items below without the owner's words are cautious defaults taken for the owner (their standing word « Stop les questions »).

1. effort-Q1 (owner): effort is settable in the configuration, and Drivers can run at `medium`.
2. effort-Q2: the shipped default is `medium` for the four Driver roles only (CR, stack, QA, release). Every other role keeps the host's default; verifiers and inspectors are not lowered.
3. effort-Q3: per role and per host, like `model`; the project's `chantier.yaml` overrides the shipped default; `playbook` prints it and `/chantier:configure` sets it. The web board's Configuration page is out of scope.
4. effort-Q4: applied on every host that gives a means at an agent's start; a host or means that cannot apply it says so in one line, never silently, and never uses another model or agent to get it.
5. effort-Q5: escalation and fallback keep their meaning.
6. effort-Q6: a native subagent may inherit its parent's effort (establish it for real): lowering the Drivers must not silently lower their verifiers, inspectors or other workers, so effort-Q2 stays true.

The owner's direction for the whole program (2026-12-03): « trouver les leviers pour minimiser les coûts sans perdre en précision. Je peux admettre un temps d'exécution un peu plus long. » A saving that loses precision (verification, review, audit, a rule) is not one; a longer run is acceptable when it costs less.

The writer's questions, 2026-12-03, taken for the owner:
effort-Q7: Copilot stays refused; no trial in this CR or before the release.
effort-Q8: only an option named `effort`; mapping onto another provider's option is out of scope.
effort-Q9: an escalated or fallback model keeps the role's effort, as specified.

Spec critic: yes, a configuration the user sees and a host behaviour at every Driver's start
Destination: next batch (3-ready). One stack batch with the other seven CRs of 2026-12-03; the batch ends with the cost eval.
