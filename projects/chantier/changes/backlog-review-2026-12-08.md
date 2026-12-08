# Revue critique du backlog, 2026-12-08 (Claude Fable 5.2, effort medium)

Propositions seulement : rien n'est jeté, fusionné ni déplacé sans le oui de l'utilisateur.

**Totaux : 71 éléments (46 inbox, 25 P1) : 9 gardés, 7 fusionnés, 55 abandonnés.**

## Gardés (9)

- `continuous-stack` : tu le veux clairement (2026-12-04), et le lot 33 a posé 4 demandes partielles contre ton ordre (`batch-33.md` ligne 138).
- `batch-timeline-view` : ta demande directe du 2026-12-03, en P1, avec l'image.
- `claude-code-permission-guidance` : ta demande directe du 2026-11-27. Aucun commit ne l'a traitée depuis.
- `docs-sphinx-rtd` : ta demande directe. Rien n'est fait dans le dépôt.
- `card-inventory-open-rows` : « il faut finir ça ». À garder comme but seul, pas comme liste de 155 Ko. Première étape : dire si le rework est fini depuis la v0.16.0.
- `pr-body-outside-reader` : le défaut le plus fréquent. 15 passes du Verifier refusées sur 12 CR au lot 33 (`batch-33.md` ligne 88), déjà cité au lot 31. Corriger de préférence en allégeant le contrôle, pas en ajoutant du texte de carte.
- `stack-base-known-late` : 3 CR ont refait check, CI et long gate (`batch-33.md` ligne 92). Le correctif est une ligne imprimée par le CLI, sans règle.
- `flaky-seat-take-watcher-ci-case` : cas instable du long gate, vu 4 fois (CI, local, 2 gates de CR-561). La cause est trouvée.
- `foreman-skips-project-rules-and-audit-c9` : la fausse alerte C9 a fait échouer le run 10 (396/398). Elle est toujours là (`evals/kit/audit.py` lignes 1025-1030, aucun filtre `--help`). `foreman.md:9` dit toujours « Read rules » sans commande.

## Fusions (7)

- `ready-crs-sit-in-draft-with-no-ask-parti` → `continuous-stack` : c'est le côté « continu » du même sujet.
- `the-last-cr-of-a-shrunk-stack-keeps-its-` → `continuous-stack` : même code (`stack_shape.py:16`). Le défaut est confirmé, le contournement est documenté (5b0fd124).
- `take-prints-the-old-worktree-base-after-` → `stack-base-known-late` : même besoin, dire la bonne base au Driver.
- `flaky-surface-entry-server-json-read` → `flaky-seat-take-watcher-ci-case` : même fichier, même preuve du debugger. `run_scenario.py:2504` lit toujours sans réessai.
- `simplify-cards-and-prompts` → `card-inventory-open-rows` (demandé par toi) : c'est le programme dont l'autre est la suite. Un seul dossier suffit.
- `docs-style-guide` → `docs-sphinx-rtd` (demandé par toi) : ton souhait « pas de slop » est déjà dans la demande Sphinx. Le guide ajoute une règle dans `AGENTS.md` et un contrôle de l'Inspector.
- `surface-getting-started` → `docs-sphinx-rtd` (demandé par toi) : c'est une page de tutoriel. La partie « source de la branche » ajoute de la configuration, à laisser.

## Abandons (55)

**Déjà fait ou dépassé**

- `next-stack-refused-stack-driver` (demandé par toi) : `next stack --lease` existe (`next_advice.py:68`).
- `pr-conflict-detect-and-rebase-order` (demandé par toi) : le hub écrit `pr-conflicting@1` (`hub/batch_prs.py:88`).
- `two-surface-servers-run-at-once-on-one-p` : un seul serveur par surface, par `hub.lock` (`AGENTS.md`, `board/command.py:314`).
- `which-build-starts-the-surface-server-wi` : réglé par la règle de build et `serve --restart` (`topics/board-restart.md`).
- `watcher-ends-after-2-h-with-no-event-don` : la fin à 2 h ne joue plus pendant un lot (`AGENTS.md`). Le nettoyage des jonctions reste, mais le plantage est corrigé (`core/files.py:182`).
- `drivers-compact-not-hand-back` (demandé par toi) : fait (`cr-driver.md:14`, `chantier.defaults.yml:162`, `autocompact: 300000`).
- `driver-checkpoint-and-a-ready-restart-br` : `brief` écrit le brief de reprise, et le brief du Driver fait 9,3 Ko contre 44.
- `driver-context-second-cut` : ses mesures portent sur les anciennes cartes, retirées par 7714288e.
- `driver-card-leads-left-by-role-cards-sti` : vise `driver.md`, qui n'existe plus (7714288e).
- `session-start-split-fix-citation-re-read` : vise des fichiers retirés par 7714288e.
- `t3code-ci-wait` : `topics/ci-wait-t3code.md` existe (d625d8e1).
- `scenario-s-surface-board-webui-step-must` (demandé par toi) : le scénario prend un port libre (`run_scenario.py:2544`), et plus aucun 8765 en dur.
- `local-just-scenario-passes-while-the-use` : même correction.
- `run-the-long-gate-on-main-after-v0-15-1` : sans objet. La v0.16.0 est sortie et le lot 33 a passé le long gate.
- `foreman-idle-wakes` (demandé par toi) : tu l'as mis en pause. Le watcher du Foreman et `next` en sont sortis (`AGENTS.md`), puis l'étude de coût du 2026-12-03.
- `foreman-s-stack-lease-goes-stale-with-no` : `lease hold` existe.
- `forward-a-point-to-another-project-seat-` (demandé par toi) : la route « inbox de la même surface » existe (`topics/grill-surface.md`). Le reste est une commande de plus.
- `native-background-agent-cost-trial` (demandé par toi) : l'essai est fait et la limite écrite (9b5b8599, 9716cdee). T3 Code interdit le moyen, donc la mesure en dollars ne changerait rien.
- `evals-rework` (demandé par toi) : `AGENTS.md` fige maintenant `real-foreman` et le run 8 comme référence. Renommer 220 endroits casse la comparaison, et Copilot ne sert plus.
- `415-eval-operator-from-phone` (demandé par toi) : repose sur Remote Control de Claude Desktop. Les evals tournent sur T3 Code.
- `batch-takeover` (demandé par toi) : un seul cas (lot 20). `login` et `cli.run` répondent au besoin depuis une autre machine.
- `a-batch-s-host-cannot-change-claude-desk` (demandé par toi) : défaut réel, mais de transition. Les lots s'ouvrent sur T3 Code, et leur coût est compté (4e5c55ff).

**Réel, mais trop rare ou trop petit pour un CR**

- `gate-finish-moved-folder` : il faut une annulation pendant un gate, et le CR est annulé de toute façon.
- `stack-lease-wrong-command` : le stack driver a continué seul, 3 fois, sans dégât.
- `steering-commands-accept-epoch` : 4 erreurs d'usage, chacune réglée par un nouvel appel.
- `owed-local-long-gate` : le vrai problème est la règle Windows d'`AGENTS.md`, trop fine. Le job ubuntu couvre.
- `release-driver-resumed` : une fois par lot, quelques dollars. Le correctif ajoute des lignes d'hôte.
- `release-drafts-are-a-worker-s-job-not-th` (demandé par toi) : la cause (contexte plein au lot 30) n'est pas revenue au lot 33.
- `release-cr-second-order-merged-records` : lu dans le code, jamais vu, sans effet.
- `scenario-welcome-check-reads-the-op-coun` : toujours `== 28` (`run_scenario.py:2044`). Une ligne à changer quand on ajoute une op.
- `live-ready-tests-no-color` : seulement si le shell pose `NO_COLOR`. Non revu depuis.
- `pane-screenshots-as-permalinks-off-the-c` : seulement pour un CR du volet dans une pile.
- `follow-ups-of-the-board-griller-cr-449` : cinq détails, aucun n'a gêné.
- `close-no-pr-cr` : un cas. Le renvoi au backlog suffit.
- `write-guard-git-gh-and-glab-can-redirect` : trou confirmé (`hooks/register.tsx:866`). Dégât : un fichier temporaire égaré.
- `a-coder-can-end-its-round-while-its-back` : une fois. La règle existe déjà (`topics/worker-shell.md`).
- `a-worker-can-be-started-before-its-brief` : deux démarrages perdus, sans autre effet.
- `foreman-relay-list-the-recorded-agent-id` : le nettoyage dit déjà pourquoi il garde un worktree.
- `order-merged-says-nothing-about-work-lef` : un cas. Le travail n'est pas perdu.
- `round-counter-lags-the-real-count-each-e` : lot 09 d'un autre projet, pas revu au lot 33.
- `a-long-gate-cannot-be-waited-on-in-a-tur` : la carte dit déjà de lancer le gate au premier plan. Le correctif est une commande de plus.
- `cli-refuses-a-run-without-project-when-a` : erreur de mise en place, une fois par projet. Correction non confirmée dans le code.
- `the-eval-sandbox-can-take-a-new-base-and` : né d'une panne de GitHub Actions, un jour.
- `a-checkout-s-plugin-build-will-not-impor` : l'affirmation sur Python 3.18 n'est pas vérifiée et ne presse pas (`scripts/hatch_build.py:43`).
- `gitlab-approval-proof` : il faut un compte GitLab que tu n'as pas.

**Ajoute des règles ou de la surface**

- `513-sc27-card-gates-process` (demandé par toi) : des contrôles de processus en plus. C'est le contraire du principe.
- `spec-critic-does-not-check-that-a-stated` : une ligne de carte pour un cas.
- `reliable-grill-question-form-on-copilot-` : du texte pour Copilot, que tu n'utilises plus.
- `batch-cr-depends-on-deferred-work` (demandé par toi) : un cas. La demande dit elle-même qu'un contrôle de `depends.json` ne l'aurait pas vu.
- `an-agentic-security-review-at-the-end-of` (demandé par toi) : un projet peut déjà ajouter son étape de revue (`review-step.md`). Le reste est une option de coût.
- `mutation-testing-driver` (demandé par toi) : un nouveau rôle. Il attend la note de Studio, absente du dossier.
- `shortcut-commands` (demandé par toi) : quatre commandes pour des ordres qu'une phrase donne déjà.
- `autonomy-command` (demandé par toi) : même raison.
- `tui-live-batch-kanban` (demandé par toi) : demande incomplète depuis le 2026-11-25. La vue chronologique gardée couvre le besoin.
- `test-ceiling-decision` (demandé par toi) : ce n'est pas un CR. Lancer `just test` trois fois machine au repos, puis tu décides.

## Ce que je n'ai pas pu vérifier

- Les `events.jsonl` du lot 33 sont supprimés à la clôture. Pour ses points, je n'ai que `5-archives/batches/batch-33.md`.
- Je n'ai pas ouvert les archives de `markdown-okf-schema-studio` (lots 09 et 11). Leurs 15 éléments sont jugés sur le code de chantier seul ; deux sont fusionnés, les autres abandonnés.
- Je n'ai lancé aucun test : `live-ready-tests-no-color`, `round-counter-lags…` et `take-prints-the-old-worktree-base…` ne sont pas reproduits.
- Six éléments viennent de ton mot global « transfère-lui les CR » (rétro du lot 11) et non d'une demande par point. Je ne les ai pas marqués : `a-coder-can-end…`, `a-worker-can-be-started…`, `foreman-relay-list…`, `order-merged-says-nothing…`, `spec-critic…`, `write-guard…`.
