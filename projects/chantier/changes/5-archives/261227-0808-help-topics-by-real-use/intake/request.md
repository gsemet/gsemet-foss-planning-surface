# Sort the help topics by real use; drop the cards' topic index

From the Griller's review of chantier's mechanics, 2026-12-23, kept by the user (proposal A4). Not grilled.

Measured at v0.19.0: references/topics/ holds 209 files, 384,617 bytes, against 170,932 bytes of role cards. Cost eval run 13 (evals/results/real-foreman-2026-12-17-run13.md) read 27 distinct topics in 45 help calls. The CR Driver's card (5,029 bytes) ends with a 'Rare cases' index of about 1.6 KB that every Driver reads, while a refusal or a next: line already names the topic.

Asked: a measure, on real batches and not only the eval, of which topics are never read; the user then decides what is merged or removed (a protective rule is placed elsewhere first, as card-cleanup-Q1 decided). And the topic index leaves the cards where the CLI already names the topic at the moment it is needed.