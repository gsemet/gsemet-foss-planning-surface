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

The spec critic, 2026-12-03, its questions taken for the owner:
effort-Q10: establish in a real run, before the change ships, whether a Driver at `medium` passes its effort to its native workers; if it does, the Driver passes each worker its role's effort, the host's default included, explicitly. The closing eval reads one verifier's and one inspector's effort from their transcripts.
effort-Q11: on Claude Code the Drivers' `medium` comes only from the configuration, passed through the `Agent` tool's `effort` parameter; agent files carry no effort, so a reset really resets.
Spec-critic fixes to apply (next writer run):
- `effort-at-start` on t3code names both ways: `delegate_task` `target.options.effort` for a Driver, `Agent`'s `effort` for a native worker; say the spec's place in the stack: after `never-start-a-worker-as-a-full-thread`, which rewrites the same `start-driver` row.
- Mark as unproved that Claude Code reads a subagent's effort from its definition and that both hosts list the same five values; cite where each comes from; add them to what the closing eval proves.
- Remove the questions section (settled by effort-Q7, Q8, Q9) and reword the Copilot bullet: refused, no trial in this CR or before the release.
- Evidence 3: a batch opened before the change prints no effort; one opened under a config with `effort` keeps it after the config changes.

The second writer run's question, 2026-12-03, taken for the owner:
effort-Q12: if a worker inherits its Driver's effort, the "host's default" the Driver passes is the value recorded in the `effort-at-start` row of the host file, taken from the inheritance run; no effort per model or per worker role is shipped in the defaults (effort-Q2).
Next writer run: apply effort-Q12 only and remove the questions section.

Spec critic: yes, a configuration the user sees and a host behaviour at every Driver's start
The owner, 2026-12-03: « Non ferme pas le batch. » The eight CRs of that day join batch-33 as a stack, which ends with the cost eval.
Destination: running batch batch-33.
