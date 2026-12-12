# Ménage des cartes : nouvelle vérification (Fable, 2026-12-10)

Lecture seule, sur chantier `main` à `511b6e37` (v0.17.0). Rien n'a été modifié hors ce fichier.
Les tailles sont celles de git (fins de ligne LF). `brief` n'a pas été lancé (il écrit dans le
dossier git) : les tailles des briefs sont les plafonds de `tests/test_brief_bytes.py`, arrondis à
100 octets au-dessus de la mesure.

## Verdict

- Le plan du 2026-11-27 reste juste sur le fond, mais sa cible (55 fichiers, 130 Ko) n'est plus le
  bon guide : le texte des pages d'aide est revenu à sa taille d'avant le ménage.
- Il reste du ménage utile, et il est petit : deux CR de texte et une CR de garde suffisent pour
  l'essentiel du gain mesuré. Le reste du plan (15 CR de code, 8 CR de guides) ne vaut pas d'être
  lancé maintenant.
- Ce qui coûte du contexte aujourd'hui n'est pas le nombre de pages : ce sont une vingtaine de pages
  dites « cas rares » que les agents lisent à presque chaque démarrage.

## 1. L'état aujourd'hui

`skills/chantier/references` :

| | 2026-11-27 (`4d12a5b`) | v0.16.0 | aujourd'hui |
|---|---:|---:|---:|
| fichiers | 330 | 244 | 247 |
| octets | 612 576 | 639 039 | 651 601 |
| pages d'aide (`topics/`) | 296, 353 279 o | 208, 339 296 o | 211, 353 206 o |
| noms de sujets (`topics.json`) | 240 | 193 | 196 |

Par nature, aujourd'hui :

| nature | fichiers | octets |
|---|---:|---:|
| pages d'aide `topics/` | 211 | 353 Ko |
| cartes de rôle et plancher (racine) | 20 | 55 Ko |
| `concepts.md` | 1 | 33 Ko |
| `status-layout.md` | 1 | 12 Ko |
| autres à la racine (modèles PR et release, `init`, `routing`, `sync-checkout`, `configure`, `griller-skill`, exemple) | 8 | 38 Ko |
| `topics.json` (donnée, non lue par un agent) | 1 | 50 Ko |
| lignes d'hôte (`hosts/*.json`, lues une ligne à la fois) | 3 | 87 Ko |
| `hosts/claude-code.md` (les règles d'autorisation) | 1 | 24 Ko |
| notes de forge | 2 | 1,6 Ko |

Ce que chaque rôle reçoit au démarrage (plafonds des briefs, octets) : Chief of Staff 10 100,
CR Driver 8 400, Stack Driver 8 000, Release Driver 7 750, Foreman 7 300, Verifier 6 550,
Griller 5 800, Inspector 4 600, Coder 4 300, les autres entre 2 900 et 4 100.
Cibles du plan : Chief of Staff et Foreman 8 000, CR Driver 7 000. Le Foreman y est ; le Chief of
Staff est remonté de 9 000 à 10 100 ; le CR Driver est à 8 400.

Pages d'aide ouvertes à chaque rôle (`help --for`) : Chief of Staff 146 sujets (257 Ko de pages, une
liste de 9,4 Ko), Foreman 64 (99 Ko), CR Driver 33 (61 Ko), Release Driver 27, Stack Driver 25,
Griller 21, Verifier 6, les autres 1 à 4. La plus grosse réponse de `help` fait 7,3 Ko
(`direct-mode`), contre 26 Ko avant.

Ce qui est réellement lu, mesuré par l'éval run 11 (2026-12-09, 5 CR, 48 agents, T3 Code,
`evals/results/cost-real-foreman-2026-12-09-run11.json`) :

| lu dans la run | caractères | dont |
|---|---:|---|
| pages d'aide | 467 922 | CR Drivers 218 745 (5 agents), Verifiers 119 079 (18), Foreman 38 043, Stack Driver 37 827, Inspectors 24 051 (11) |
| briefs | 371 375 | Verifiers 152 309, CR Drivers 73 886, Inspectors 61 116 |
| fichiers de cartes lus à part | 120 024 | Inspectors 58 690, CR Drivers 32 291, Verifiers 18 508 |

84 appels `help <sujet>` dans la run (cible : moins de 60 demandes d'aide, manquée à 89). Les sujets
les plus lus : `verifier-description` 18, `pr-images` 17, `worker-shell` 16, `inspector-audit` 11,
`verifier-delta-matrix` 10, `verifier-before-after` 9, `ci` 7, `closing` 7, `cr-rounds` 6,
`cr-ship` 6, `conflicts` 5, `cr-workers` 5, `pr-extras` 5, `steering-messages` 5, `cr-handback` 4.
Cinq sujets demandés n'existent pas (`pr-template` deux fois, `pr-body`, `order-done`, `agents-set`,
`end-turn-background`).

Ce que ces chiffres disent :
- 18 Verifiers sur 18 lisent `verifier-description`, 17 lisent `pr-images`, 11 Inspectors sur 11
  lisent `inspector-audit`. Ce ne sont pas des cas rares : c'est du texte de démarrage placé derrière
  un appel de plus.
- Chaque CR Driver lit environ 9 pages du même chemin (tours, livraison, CI, clôture, remise), soit
  environ 44 000 caractères d'aide par Driver.
- `pr-template.md` (6,1 Ko) est très probablement le fichier de carte lu à part : 6,4 Ko par
  CR Driver et 5,3 Ko par Inspector. Déduit des tailles, non vérifié dans les transcriptions.
- Le premier appel d'un Driver ou du Foreman pèse environ 51 600 tokens, celui d'un worker 12 000,
  pour des briefs de taille voisine. L'écart vient de l'hôte (la session T3 Code), pas des cartes :
  aucun ménage de cartes ne le réduira. La cible « premier appel du Driver sous 25 000 » est hors de
  portée de ce CR.

Depuis v0.16.0 le texte regrossit : +14 Ko de pages en une version, et les pages sont revenues à
353 Ko, la taille d'avant le ménage. Chaque CR de fonction ajoute sa page ; six des CR de batch-35
ou en cours de spécification en ajoutent une (voir la section 4). Aucun test ne tient un total : le
test `test_every_topic_stays_within_its_figure` tient un chiffre par sujet, que chaque CR relève.

## 2. Les étapes 4 à 7 du plan

Fait = livré. Valable = encore à faire et utile. Faible = encore vrai, gain trop petit pour son coût.

| étape du plan | état | preuve |
|---|---|---|
| 4.6 `status --report` imprime le rapport rempli | valable, non fait | pas d'option `--report` ; `status-layout.md` fait 12 131 o, « lu en entier avant chaque rapport » ; run 11, constat 7 : le format n'a pas été tenu |
| 4.7 `judge` rédige la demande de fusion d'une pile | faible | `judge` existe mais n'imprime que les faits pour une pile ; 4 pages restent (11,3 Ko), lues 4 fois dans la run |
| 4.8 `next <cr>` donne chaque pas du Driver | à moitié : la commande est livrée, les pages ne sont pas vidées | les 9 pages du chemin sont lues par chaque Driver (section 1) |
| 4.9 `next --epoch` imprime les `take --note` | faible | `next` est livré ; les pages `merge`, `mode-switch`, `hold`, `stack-drop` restent, lues 0 ou 1 fois |
| 4.10 chaque refus nomme la commande suivante | en partie, non vérifié ligne par ligne | `near_misses.py`, lignes `next:` ; `refusals-to-say` reste |
| 4.11 lignes du watcher avec leur `next:` | faible, non vérifié | `watcher-events`, `watcher-lines`, `merge-recorded` restent (5,9 Ko) |
| 4.12 `seat` imprime rôle, question, titre | faible | `seat` (2,6 Ko) et `titles` (1,5 Ko) restent |
| 4.13 `open --dry-run` | dépassé pour l'instant | pas d'option ; les 4 pages `batch-plan*` (10 Ko) seront changées par `add-a-factory-alias-to-chief-of-staff`, qui touche le démarrage d'un batch |
| 4.14 `brief` pour tous les rôles | fait | 18 briefs dans `test_brief_bytes.py` ; `foreman-start`, `cr-workers`, `cr-prompt` restent comme pages |
| 5.15 `push` et `rebase` de la session qui pilote | changé par la réponse Q2, en partie fait | `chantier push` (du Driver) est livré ; 10 pages `refused-*` restent (13 Ko) et le bloc de 1,6 Ko dans la carte du Chief of Staff |
| 5.16 `restart` | valable, non fait, faible | pas de commande ; 5 pages `lost-*` (7 Ko), lues 1 fois |
| 5.17 `ci <cr>` | valable, non fait | pas de commande ; la famille `ci` (4,8 Ko, 6,8 Ko sur T3 Code) est lue par chaque Driver |
| 5.18 `pr body`, `pr check` | valable, non fait | pas de commande ; `pr-template.md` lu par chaque Driver et chaque Inspector ; `help pr-template` et `help pr-body` demandés à tort |
| 5.19 mise à jour du checkout principal par `order merged` | valable, non fait | aucun `--ff-only` hors du writer dans le code, alors qu'AGENTS.md dit que chantier le fait ; `help sync` imprime 7,1 Ko |
| 5.20 règles d'autorisation | changé par la réponse Q3 | P10 vérifie déjà (`allow_samples.py`) ; `hosts/claude-code.md` (24 Ko) et 5 pages restent : c'est le sujet du CR P2 `claude-code-permission-guidance` |
| 6 les guides, une famille par CR | non fait | 211 pages pour 196 noms ; aucun dossier `guides/` |
| 7.29 réécriture des six grosses cartes | en partie | les cartes sont courtes (Chief of Staff 7,9 Ko, Foreman 5,2 Ko, CR Driver 5,2 Ko) mais denses ; la carte du CR Driver porte une liste de 21 sujets, celle du Chief of Staff 24 |
| 7.30 `concepts.md`, `routing.md`, `hosts/claude-code.md` | non fait | 33,4 Ko, 5,1 Ko, 24,4 Ko, toujours dans `references` |
| 7.31 les cinq tests | 3 sur 5 | faits : pas de `-pN`, taille des briefs, inventaire retiré de `docs/proofs`. Manquent : un total pour le dossier ; « chaque page nommée par une ligne de la CLI » (par ma recherche, 21 sujets sur 196 le sont) ; « ni outil d'hôte ni outil de forge dans une page » (par ma recherche, 43 pages nomment un hôte ou ses outils, 44 portent `gh` ou `glab`) |

Dépassé dans le plan lui-même :
- La cible « 24 guides, 130 Ko » : elle suppose les 15 CR de code des étapes 4 et 5. Leur gain se
  compte en octets de pages rarement lues ; la mesure du run 11 montre que le contexte se gagne
  ailleurs.
- 25 sujets portent encore `review_by: 0.16.0` ou `0.17.0` (38,6 Ko). Ces deux versions sont sorties
  et rien ne compte les lectures : la marque ne sert plus.

## 3. Ce qui vaut d'être lancé maintenant

Classé par gain sur coût. Les gains en appels et en caractères sont rapportés au run 11 ; ce sont des
estimations, à vérifier par l'éval de fin de batch.

### CR A. Les pages que chaque worker lit entrent dans sa carte

- Portée : `inspector-audit` (1,0 Ko) entre dans la carte de l'Inspector. `verifier-description` et
  `pr-images` (3,8 Ko à eux deux) entrent dans la carte du Verifier, réduits à ce qu'il juge (viser
  1,5 Ko). `worker-shell` : retirer de la page ce que la carte et le plancher disent déjà, et écrire
  dans les cartes quand la lire, au lieu de « rare ». `verifier-before-after` et
  `verifier-delta-matrix` restent des pages : elles dépendent du passage demandé.
- Gain attendu : environ 45 appels `help` de moins par run (89 demandes deviennent environ 45, sous
  la cible de 60), donc autant d'appels au modèle en moins ; environ 60 000 caractères lus de moins.
  Les briefs du Verifier et de l'Inspector montent d'environ 1,5 Ko et 0,8 Ko : c'est voulu, le
  texte est lu de toute façon.
- Fichiers : `verifier.md`, `inspector.md`, les cartes des autres workers pour la ligne Shell,
  4 pages, `topics.json`, `test_brief_bytes.py`, `test_help_topics.py`.
- Taille : petite, texte seul, 1 à 2 tours. Preuve : chaque règle des pages retirées retrouvée dans
  sa carte.

### CR B. Le chemin du CR Driver en une page

- Portée : `cr-rounds`, `cr-ship`, `cr-handback`, `closing`, `cr-workers`, `cr-prompt`,
  `cr-review-step` (14,1 Ko, 7 pages) deviennent une page, sans ce que `next <cr>` et les lignes
  `next:` impriment déjà (viser 6 Ko). `take` la nomme sur sa ligne `next:`. La liste de sujets de
  la carte du CR Driver passe de 21 noms à une douzaine.
- Gain attendu : environ 15 appels `help` de moins par run pour 5 Drivers, et 8 Ko de moins lus par
  Driver. Le brief du Driver baisse d'environ 0,5 Ko.
- Fichiers : 7 pages, `cr-driver.md`, `topics.json`, une ligne `next:` de `take`, les tests de
  taille.
- Taille : moyenne, 12 Ko de texte source, 2 à 3 tours. Risque : une règle qui protège perdue ; la
  CR liste chaque ligne protectrice et sa nouvelle place (réponse Q1).

### CR C. Un total qui empêche le texte de regrossir

- Portée : un test tient deux totaux, celui de `references/topics` et celui de `references`, réglés
  à la mesure après A et B. Une CR qui ajoute du texte doit relever le chiffre à la vue de tous, ou
  en retirer ailleurs. La marque `review_by` est retirée de `topics.json`.
- Gain attendu : aucun octet tout de suite ; il tient le gain de A et B. Sans lui, le ménage se
  défait : c'est ce qui s'est passé depuis v0.16.0.
- Fichiers : un test, `topics.json`.
- Taille : très petite, 1 tour. C'est le cœur du CR P2 `cognitive-load-budget` : à relier à lui, pas
  à refaire.
- Décision qui reste au propriétaire : garder aussi le chiffre par sujet, ou seulement les totaux.

### CR D. `pr-template.md` coupé en deux lectures

- Portée : le modèle et ses règles pour le Driver (environ 4,5 Ko), la liste d'audit pour
  l'Inspector (environ 1 Ko), chacun dans son fichier ; un nom d'aide `pr-template` qui répond, vu
  les deux demandes manquées.
- Gain attendu : environ 45 000 caractères de moins par run chez les Inspectors, si ma déduction sur
  le fichier lu est juste. À vérifier dans une transcription avant de spécifier.
- Fichiers : `pr-template.md`, `inspector.md` ou sa page, `topics.json`, `test_card_names.py`.
- Taille : petite, 1 à 2 tours.

### Ce qui peut attendre un second temps

- `status --report` (étape 4.6) : valable, 12 Ko relus avant chaque rapport et un format non tenu
  dans le run 11. C'est du code, de taille moyenne, et `owed-local-long-gate` touche déjà
  `status-layout.md` : après lui.
- `ci <cr>` (5.17) et la mise à jour du checkout par `order merged` (5.19) : valables, approuvés par
  la réponse Q2, mais chacun demande sa ligne dans AGENTS.md et du code. Un par batch, après A et B.

### Ce qui ne vaut pas le coût maintenant

- Les guides des familles du Chief of Staff et du Foreman (étape 6, environ 250 Ko de pages) : gros
  en octets, presque jamais lus dans la mesure (8 appels du Foreman dans la run). À faire seulement
  famille par famille, quand une autre CR ouvre déjà la famille.
- `concepts.md` vers un glossaire (7.30) : aucune lecture au démarrage, et quatre CR en cours le
  modifient. Plus tard.
- Les pages `refused-*` et le bloc de la carte du Chief of Staff : elles tiennent la route du push
  refusé, une règle de sécurité que le propriétaire a fixée. Pas sans une question à lui.
- `judge` pour la pile, `next --epoch`, lignes du watcher, `seat`, `restart`, `open --dry-run` :
  gain trop petit, ou sujet en train de changer.
- `hosts/claude-code.md` : à traiter dans `claude-code-permission-guidance`.

## 4. batch-35 et les recouvrements

batch-35 (pile, 4 places) : CR-601 à 604 en travail, CR-605 et 606 en attente. Sept dossiers de P1
portent `work/running-batch`.

| CR | fichiers de cartes qu'il touche | recouvre |
|---|---|---|
| CR-601 (issues) | `concepts.md`, `chief-of-staff.md`, `configure.md`, `hosts/claude-code.md`, nouvelle page `issues`, `topics.json`, `test_help_topics.py` | C (chiffres) |
| CR-605 | `topics/main-checkout.md`, `topics/direct-mode.md` | rien de A, B, D |
| CR-606 | `foreman.md` | rien |
| CR-602, 603, 604 | aucun | rien |
| `a-dedicated-driver-for-studies-and-exper` | `roles.yaml`, `concepts.md`, `chief-of-staff.md`, `griller.md`, `spec-writer.md`, 2 cartes neuves, `no-pr-handback`, `no-pr-accept`, `test_brief_bytes.py` | A et B par `test_brief_bytes.py` et `topics.json` |
| `add-a-factory-alias-to-chief-of-staff` | les `SKILL.md`, `chief-of-staff.md`, `griller.md`, `griller-skill.md`, `batch-plan-mode`, `batch-pause`, `where-cr-goes`, `stack-final`, nouvelle page `factory` | C |
| `issue-griller` | `roles.yaml`, `concepts.md`, `chief-of-staff.md`, `griller.md`, `titles`, `issues`, carte neuve | C |
| `offline-griller-and-on-demand-surface-sync` | `griller-skill.md`, `chief-of-staff.md`, `writer`, `watcher`, `board`, nouvelle page | C |
| `owed-local-long-gate` | `status-layout.md`, `conflicts`, `conflicts-local-gate`, `retake`, `stack-gate*`, `stack-record`, `test_help_topics.py` | B de près (`conflicts`, `retake` sont dans la liste de la carte du Driver, pas dans les 7 pages) |
| `stack-lease-wrong-command` | `stack-driver.md`, `stack-gate`, `lease-steering`, `direct-mode-switch` | rien |
| `scenario-welcome-check-reads-the-op-coun` | aucun | rien |

Lecture :
- A, B et D touchent les cartes et les pages des workers et du CR Driver. Aucun CR de batch-35 ne
  touche `verifier.md`, `inspector.md`, `cr-driver.md`, `pr-template.md` ni les 7 pages de B. Le
  seul point commun est mécanique : `topics.json` et les deux fichiers de chiffres
  (`test_brief_bytes.py`, `test_help_topics.py`), que presque toute CR modifie. Dans une pile, ce
  conflit se règle au restack.
- Ordre conseillé dans la pile : A puis B puis D dès maintenant, à la suite de ce qui est déjà en
  travail, car ils ne dépendent de rien. C en dernier, au sommet, après les CR qui ajoutent des
  pages (CR-601, les quatre P1 qui en créent), pour que son total soit mesuré une fois sur le texte
  final et ne soit pas relevé à chaque restack.
- `status --report`, s'il est lancé, vient après `owed-local-long-gate`.
- Avertissement : cinq CR en cours modifient `chief-of-staff.md`, dont le brief est déjà à 10 100 o
  pour une cible de 8 000 à 9 000. Aucune CR de ce ménage ne le touche, exprès, pour ne pas ajouter
  un sixième conflit ; son allègement est à reprendre quand ces cinq sont fusionnées.

## 5. Limites de cette vérification

- Les lectures viennent d'une seule run d'éval, sur T3 Code, en pile, avec 5 petits CR. Elle ne
  mesure ni le Chief of Staff ni le Griller (l'opérateur n'est pas compté), ni un batch réel.
- Je n'ai pas relu les 211 pages ; j'ai lu en entier les cartes du Chief of Staff, du CR Driver, du
  Verifier, de l'Inspector, le plancher et les six pages les plus lues.
- « Qui nomme chaque sujet » et « quelles pages nomment un hôte ou une forge » viennent d'une
  recherche de texte : un renvoi peut m'échapper.
- Les gains de A, B et D sont des estimations à partir des tailles et des comptes du run 11.
