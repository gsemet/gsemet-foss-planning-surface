# Answers

Destination: running batch batch-16.
The owner (2026-12-22, Chief of Staff session), verbatim: "`cyber-medium-2` et `cyber-medium-3` => oui si pas d'impact utilisateur on fait"
Rule: no behaviour change the user can see. A finding whose fix would change one is left out and reported, with the reason.
The report and the rules of cyber-analysis are in intake/.

Chief of Staff (2026-12-22), by the owner's rule "no user impact", on the specification's open questions:

1. `threadMessageLines` and `threadReplyEdit`: fix them in this CR, the output stays identical.
2. Overlapping thread comments: not in this CR; the pull request says `4769e3b7` is not fully closed. The owner decides in the morning whether it becomes an item.

Spec critic: due (the parsing of the comments stored in the user's files).

The owner (2026-12-22): the overlapping thread comments become a P3 backlog item.

The owner (2026-12-22), on the critic's finding 1: fix it in this CR. All the repeated work that can be removed with identical output, the callers' included; the pull request measures the real end-to-end time before and after and claims only that. The P3 item on overlapping comments stays for what would change the output.

Chief of Staff, on the critic's other findings: apply 2, 3 (both places use the shared function), 4 (one method with cyber-medium-2: a committed seeded comparison against today's expression kept in the test, covering the `</comment>` and `</target>` searches; check once what the runner does with a blocking test) and 5.
