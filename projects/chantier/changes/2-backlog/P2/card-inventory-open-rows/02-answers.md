Short name: `card-cleanup`

## The cleanup plan's five decisions (2026-11-27)

The owner, verbatim: « pose moi ces 5 questions une par un, avec avantage inconvenients ». The questions are section 9 of `work/fable-review-plan.md`, asked in French.

1. card-cleanup-Q1: **Delete the 65 pages, each protective rule put in its new place first.** The owner chose « A. Tout, règles replacées (recommandé) »: delete all 65 now (git keeps them); each CR says where every protective rule goes before it deletes. This replaces the earlier decision to keep each rare page one release and delete those never read.
2. card-cleanup-Q2: **The CLI does the mechanical git and forge actions, shows the commands, and only prepares the refused ones.** The owner first answered: « je serais tenté par dire tout, mais si le cli sort la ligne de commande qu il execute, le modele pourrait voir ce qui s est passé non ? le CLI doit utiliser les tools comme gh ou glab si possible ». Asked again with that, they chose « A. Refus préparé (recommandé) »: the CLI prints each command it runs and uses `gh` or `glab` where possible; it reads the CI and updates the main checkout itself; for a refused push or rebase it checks the branch and prints the exact command, and the agent runs it, so the host still checks it.
3. card-cleanup-Q3: **The user writes the allow rules, from a command made for their system; the CLI checks them; one case per host.** In their words: « le Chief of staff recommande ce qu il faut ajouter et donne la commande adaptee au systeme en cours pour copier coller facilement. Attention copilot aussi a un classifier maintenant il faudra penser a faire l equivalent sur copilot plus tard, en tout cas il faut prevoir un cas different par harnais. le cli peut faire la verification que les recommandation sont suivi pour simplifier le demarrage ». The Chief of Staff's reading, to confirm by the owner: the CLI builds the command for the running system and host and checks that the recommended rules are in place; the Chief of Staff passes it on; no agent writes the settings. The Copilot equivalent comes later; the design leaves a separate case for each host.
4. card-cleanup-Q4: **Drop the sentence inventory after one last reading of its open rows.** The owner chose « A. Après une relecture (recommandé) »: an agent reads the 329 open rows for missing rules that protect the user; then the inventory file and its three tests are removed. Its replacement: the list of protective rules and a real batch on a test project.
5. card-cleanup-Q5: **Now: the inventory's last reading, then steps 1 to 3, with a new version.** The owner chose « A. Étapes 1 à 3 (recommandé) », about 7 small CRs. The reading and the inventory's removal come before step 1, since its tests pin where each sentence lives. Steps 4 to 7 wait. No batch opens without the owner's go. The other project whose batch is open reads the cards live: the moment is to fit with it.

- 2026-12-08, the user, on starting it tonight: "Pas cette nuit".

## card-cleanup-Q6 · What the CR does now (2026-12-10)

Steps 1 to 3 shipped in v0.16.0. Asked what the CR does next, the user chose « Repasser en P2 »: later, nothing in batch-35.

## card-cleanup-Q7 · Check again, and start now if work remains (2026-12-10, supersedes Q6)

The user verbatim: « Pour le card cleanup il faut relancer un fable pour savoir si c'est encore valable. Le but est de simplifier les cartes et le contexte. S'il reste du nettoyage il faut le lancer maintenant ».
