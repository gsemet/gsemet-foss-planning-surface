# Tri du backlog chantier, 2026-12-10

Revue indépendante des 75 items (48 en `1-inbox`, 25 en `2-backlog/P1`, 2 en `2-backlog/P2`), lue
contre le code à `511b6e37` (v0.17.0) et les archives des batchs 33 et 34. Rien n'a été déplacé :
ce fichier propose, l'owner décide.

Chemins de code relatifs à `chantier/` ; `cli/` = `skills/chantier/scripts/cli/src/chantier/`,
`refs/` = `skills/chantier/references/`. ★ = demandé directement par l'owner (à lui de me contredire).

## Totaux

| Verdict | Nombre |
| --- | ---: |
| P1, prochain batch | 12 |
| P2, plus tard | 30 |
| Fusion dans un autre item | 5 |
| Corbeille (restaurable) | 28 |
| **Total** | **75** |

Après le tri : inbox vide, 12 items en P1, 30 en P2.

Le P1 tient en trois lots : le ménage des cartes (le plus lourd, environ 7 petites CR selon son
plan), trois sujets demandés par l'owner, et sept petites corrections vérifiées. Si c'est trop pour
un batch, le premier à sortir est `shortcut-commands`, puis `offline-griller-and-on-demand-surface-sync`.

## P1 : le prochain batch (12)

Demandes de l'owner :

- `2-backlog/P1/card-inventory-open-rows` ★ : le grand ménage des cartes (« Il faut finir ça », plan
  en 5 décisions du 2026-11-27, étapes 1 à 3). Toujours ouvert : 211 fichiers dans `refs/topics`
  (355 Ko), aucune garde. Repoussé le 2026-12-08 (« Pas cette nuit »), pas abandonné. Reçoit les
  deux fusions ci-dessous.
- `2-backlog/P1/a-dedicated-driver-for-studies-and-exper` ★ (2026-12-09, « en P1 ? ») : coût mesuré,
  l'étude CR-580 a coûté 16,33 $ en 4 tours de boucle codeur (`5-archives/batches/batch-34.md`).
- `2-backlog/P1/the-owner-s-comment-on-an-issue-starts-a` ★ (2026-12-09) : partie A, la seule déjà
  spécifiée (`03-change-spec.md`). Les parties B et C attendent en P2.
- `1-inbox/offline-griller-and-on-demand-surface-sync` ★ (2026-12-08) : le Griller a refusé de noter
  une demande parce que le writer ne tournait pas. Blocage réel de l'owner. À griller avant le batch.
- `2-backlog/P1/shortcut-commands` ★ (grillé « assez » le 2026-11-25, promis pour le batch-32) : pas
  livré, `skills/` ne contient que `chantier`, `chief-of-staff`, `configure`, `griller`, `status`.

Petites corrections, chacune vérifiée encore ouverte :

- `2-backlog/P1/owed-local-long-gate` : CR-566 a fusionné sans long gate Windows local (rétro batch-33).
  Touche une règle de sûreté de `AGENTS.md`.
- `2-backlog/P1/stack-lease-wrong-command` : 3 refus trompeurs « claim lost » (rétro batch-33). Le
  message nomme la bonne commande : un guide, pas une règle.
- `2-backlog/P1/steering-commands-accept-epoch` : vérifié, `note`, `log`, `handoff` et `asks` n'ont
  toujours pas `--epoch` dans leur `--help` (lancés ce jour) ; 4 erreurs d'usage, une note perdue.
- `2-backlog/P1/gate-finish-moved-folder` : 1 long gate rouge et sa relance. La garde
  `cli/commands/gate.py:226` date du 2026-11-13 (`d9692b07`), avant le signalement : pas corrigé.
- `1-inbox/live-ready-tests-no-color` : reproduit ce jour, `NO_COLOR=1 pytest test_live_ready.py`
  donne 2 échecs, 38 réussites.
- `1-inbox/scenario-welcome-check-reads-the-op-count` : toujours en dur, `scenario/run_scenario.py:2054`
  (`== 28`) ; a cassé deux CR de suite (CR-449, CR-458).
- `1-inbox/flaky-test-board-griller-moved-folder-ca` : vu deux fois (CR-481 au batch-31, CR-586 au
  batch-34) ; aucun commit ne le corrige depuis.

## P2 : plus tard (30)

Demandes de l'owner, pas pour ce batch :

- `2-backlog/P1/autonomy-command` ★ : grillé ; vient après `shortcut-commands` (sa propre réponse).
- `2-backlog/P1/issue-griller` ★ et `2-backlog/P1/issue-sync` ★ : parties B et C, après la partie A.
- `2-backlog/P1/receive-forge-webhooks-across-the-owner-` ★ : idée, le polling vient d'abord.
- `2-backlog/P1/claude-code-permission-guidance` ★ (« met en P1 », 2026-11-27) : je le descends.
  Depuis, `chantier push` a traité le coût mesuré (13 refus du classifieur, `AGENTS.md`) et les
  batchs tournent sur T3 Code. À contredire si l'owner y tient.
- `2-backlog/P1/batch-takeover` ★ : grillé le 2026-11-16, spec annulée ; aucun cas depuis.
- `2-backlog/P1/docs-sphinx-rtd` ★ et `2-backlog/P1/docs-style-guide` ★ : « on traitera plus tard la
  doc » ; les PR brouillons 346 et 347 datent du batch-28 et sont à refaire.
- `2-backlog/P1/evals-rework` ★ : pas fait (`evals/` a toujours `full`, `real-direct`, `copilot`,
  `ticket-summary`). À re-griller : la campagne T3 Code est arrivée depuis.
- `2-backlog/P1/surface-getting-started` ★ : classé « P3, later » par l'owner.
- `2-backlog/P1/test-ceiling-decision` ★ : mesure seule. Moins pressant depuis que la CI est le gate
  (CR-588) et que les workers testent ce qu'ils changent (CR-586).
- `2-backlog/P1/tui-live-batch-kanban` ★ (« en P1 », 2026-11-25) : je le descends. La question sur
  le second point est sans réponse, et le board a depuis sa page Batch avec Timeline (CR-593).
  Rien dans `cli/clients/tui`.
- `2-backlog/P2/cognitive-load-budget` ★ et `2-backlog/P2/ticket-lifecycle` ★ : restent en P2.
- `1-inbox/mutation-testing-driver` ★ : « P2, later » ; la note de Studio est prête.
- `1-inbox/native-background-agent-cost-trial` ★ (2026-12-03) : essai de coût, gain estimé 6 à 10 %.
  Bon premier sujet pour le Driver d'études du P1.
- `1-inbox/an-agentic-security-review-at-the-end-of` ★ : relayé par Studio, précision de l'owner.
- `1-inbox/batch-cr-depends-on-deferred-work` ★ : un seul cas, et la dépendance était en prose, donc
  un contrôle de `depends.json` ne l'aurait pas vue.
- `1-inbox/forward-a-point-to-another-project-seat-` ★ (« bonne idée ») : ajoute une commande
  `forward` et cinq règles. À réduire au grill.
- `1-inbox/eval-audit-c9-check-epoch-per-command-no` ★ (« Non, à part ») : rend l'audit plus strict,
  peut faire échouer des runs qui passent.
- `1-inbox/a-batch-s-host-cannot-change-claude-desk` ★ (l'owner demande pourquoi) : toujours aucune
  commande pour changer l'hôte. Le coût T3 Code, lui, est livré (CR-565).

Défauts réels, sans urgence :

- `2-backlog/P1/release-driver-resumed` : 7 démarrages au batch-33, mais la release du batch-34
  (CR-599) a coûté 3,22 $. La reprise d'un sous-agent sur T3 Code est marquée `untested`
  (`refs/hosts/t3code.json`, `resume-subagent`).
- `1-inbox/write-guard-git-gh-and-glab-can-redirect` : toujours vrai, `hooks/register.tsx:768`
  (`EXEMPT = git, gh, glab`). Dégât vu : un fichier resté dans `/tmp`.
- `1-inbox/the-last-cr-of-a-shrunk-stack-keeps-its-` : toujours vrai, `cli/stack_shape.py:17` ; une
  sortie existe (`--outside-stack`).
- `1-inbox/a-long-gate-cannot-be-waited-on-in-a-tur` : vu une fois ; `gate` n'a que `--stop`.
- `1-inbox/cli-refuses-a-run-without-project-when-a` : jamais vu en vrai ; le refus n'existe pas
  dans `cli/`.
- `1-inbox/follow-ups-of-the-board-griller-cr-449` : 5 retouches ; une vérifiée encore là
  (`BOARD_COMMAND = 'chantier board'`, `cli/clients/web/js/panel/griller-view.js:9`). La règle
  d'autorisation trop large du Griller headless est la seule qui compte.
- `1-inbox/reliable-grill-question-form-on-copilot-` : toujours vrai (`ask_user` absent de
  `refs/hosts/copilot.json`) ; Copilot n'est pas l'hôte du moment.
- `1-inbox/round-counter-lags-the-real-count-each-e` : Studio batch-09, v0.15.1 ; non revérifié.
- `1-inbox/gitlab-approval-proof` : attend un compte GitLab de l'owner.

## Fusions (5)

- `2-backlog/P1/simplify-cards-and-prompts` → `card-inventory-open-rows`. Le programme est livré
  (bascule des cartes, `7714288e`, batch-31) ; le reste est dans l'item du ménage. Garder son
  dossier `work/` : `AGENTS.md` cite ses études (`study-fable`, `study-fable-v2`, `study-classifier`).
- `2-backlog/P1/513-sc27-card-gates-process` → `card-inventory-open-rows` (son but 4, « quelque chose
  garde les cartes courtes »). Les champs `home`, `count`, `why not code` existent déjà
  (`cli/commands/retro_draft.py:20-22`) ; le reste ajoute des règles, et l'owner a écarté quiz et evals.
- `1-inbox/allow-isolated-grillers-to-start-the-sur` → `offline-griller-and-on-demand-surface-sync` :
  même besoin, griller sans Chief of Staff ni serveur joignable.
- `1-inbox/foreman-s-stack-lease-goes-stale-with-no` → `stack-lease-wrong-command` : même zone, les
  refus du bail de stack.
- `1-inbox/document-prefixed-and-unprefixed-skill-c` → `docs-sphinx-rtd` : un paragraphe de README
  (`README.md:321` nomme déjà les deux formes).

## Corbeille (28)

Déjà fait, vérifié :

- `1-inbox/flaky-surface-entry-server-json-read` : `surface_entry` relit avec la reprise Windows
  (`scenario/run_scenario.py:2514-2521`, `e419dcfd`, CR-591).
- `1-inbox/next-stack-refused-stack-driver` : `next stack` est accepté (`cli/commands/next_advice.py:37`).
- `1-inbox/pr-conflict-detect-and-rebase-order` : ligne `pr-conflicting@1` (`cli/hub/journal.py:16`,
  CR-547 archivée).
- `1-inbox/ready-crs-sit-in-draft-with-no-ask-parti` : CR-596 (`14a0a1f4`) et CR-597 (`bf8979d1`).
- `1-inbox/drivers-compact-not-hand-back` ★ : `context.autocompact: 300000`
  (`config/chantier.defaults.yml:178`, CR-548).
- `1-inbox/two-surface-servers-run-at-once-on-one-p` : un seul serveur par surface, verrou
  `hub.lock` (`AGENTS.md` ; `cli/board/command.py:314`).
- `1-inbox/which-build-starts-the-surface-server-wi` : réglé par la règle du build de la session dev
  (`AGENTS.md`, board-restart-Q2).
- `2-backlog/P1/t3code-ci-wait` : `refs/topics/ci-wait-t3code.md` (`d625d8e1`, CR-559).
- `1-inbox/local-just-scenario-passes-while-the-use` et
  `1-inbox/scenario-s-surface-board-webui-step-must` ★ : le scénario prend un port libre
  (`scenario/run_scenario.py:2553-2557`) et un serveur qui trouve 8765 pris prend le suivant
  (`scenario/README.md:573`). Lu, pas rejoué avec un board ouvert.

Obsolète :

- `1-inbox/run-the-long-gate-on-main-after-v0-15-1` : v0.16.0 et v0.17.0 sont sorties depuis.
- `1-inbox/driver-card-leads-left-by-role-cards-sti` et `1-inbox/session-start-split-fix-citation-re-read` :
  visent `driver.md`, `session-start.md`, `hosts/copilot.md`, qui n'existent plus.
- `1-inbox/driver-context-second-cut` et `1-inbox/driver-checkpoint-and-a-ready-restart-br` : mesures
  des anciennes cartes. Le brief du Driver est passé de 44 Ko à 9,3 Ko, `brief` écrit le fichier de
  reprise, la limite est à 300 000.
- `1-inbox/foreman-idle-wakes` ★ (mis en pause par l'owner) : le watcher du Foreman est livré et le
  Foreman tourne sur Sonnet (CR-581) ; au batch-34 il a coûté 19,60 $ sur 240,19 $, soit 8 %, contre
  25 % au batch-29.
- `2-backlog/P1/415-eval-operator-from-phone` ★ : route Remote Control de Claude Desktop ; les evals
  tournent sur T3 Code (run 11). PR brouillon 386 du batch-29.
- `1-inbox/watcher-ends-after-2-h-with-no-event-don` : le watcher ne s'arrête plus pendant un batch
  qui tourne ou en pause avec des PR ouvertes (`AGENTS.md`, CR-555). La moitié « jonctions » n'a
  pas été vérifiée.
- `1-inbox/take-prints-the-old-worktree-base-after-` : CR-594 (`ad046648`) annonce la base de la
  chaîne. Couverture du cas exact non rejouée.
- `1-inbox/order-merged-says-nothing-about-work-lef` : la cause est fermée par CR-558 (jamais prêt
  sans verdict à sa tête).
- `1-inbox/release-drafts-are-a-worker-s-job-not-th` ★ (« oui » du 2026-11-22) : la release du
  batch-34 a coûté 3,22 $ sans tour ; le coût mesuré a disparu.

Vu une fois, sans dégât, ou correctif qui n'ajoute qu'une règle :

- `1-inbox/a-coder-can-end-its-round-while-its-back` : la règle existe déjà (`refs/review-step.md:5`).
- `1-inbox/a-worker-can-be-started-before-its-brief` : priorité basse à l'origine ; il faudrait un hook.
- `1-inbox/foreman-relay-list-the-recorded-agent-id` : priorité basse ; le nettoyage nomme déjà le cas
  (`cli/commands/tidy.py:65`).
- `1-inbox/spec-critic-does-not-check-that-a-stated` : une ligne de carte pour un cas.
- `1-inbox/release-cr-second-order-merged-records` : lu dans le code, jamais vu.
- `1-inbox/the-eval-sandbox-can-take-a-new-base-and` : une fois, pendant une panne de GitHub Actions.
- `1-inbox/a-checkout-s-plugin-build-will-not-impor` : Python 3.18 n'existe pas encore ; affirmation
  d'un Driver, jamais étudiée.

## Non vérifié

- Les deux items du port 8765 : jugés faits sur lecture du scénario, pas rejoués avec un board ouvert.
- `watcher-ends-after-2-h` : le nettoyage des jonctions au passage en done.
- `take-prints-the-old-worktree-base` : CR-594 touche la base de chaîne, cas exact non rejoué.
- `round-counter-lags` et `foreman-s-stack-lease-goes-stale` : vus sur Studio en v0.15.1, non
  reproduits sur v0.17.0.
- `write-guard` : `EXEMPT` est toujours là ; je n'ai pas rejoué `git diff > /tmp/x`.
- `gate-finish-moved-folder` : pas reproduit ; je conclus « pas corrigé » de la date de la garde.
- `release-cr-second-order-merged-records` : pas essayé.
- `a-checkout-s-plugin-build` : l'affirmation sur Python 3.18 n'a pas été vérifiée ; le fichier
  `.pth` existe bien (`scripts/hatch_build.py:24`).
- `release-drafts` et `release-driver-resumed` : jugés sur le coût de CR-599, pas sur la lecture du
  déroulé de la release v0.17.0.
- Les specs longues (`03-change-spec.md`, `work/`) n'ont pas été lues en entier ; j'ai jugé sur la
  demande, l'intention et les réponses.
