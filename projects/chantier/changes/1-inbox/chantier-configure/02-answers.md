Short name: `configure`

## Answers

Given by the owner before any grill (2026-12-01), verbatim:

1. « Aussi prépare une autre CR pour le prochain batch: /chantier:configure pour setup les modèles, taille de contexte etc, par questions réponses dans le chat. Le but est d’aider le user configurer ses modèles favoris dans son harnais (ex: dans T3 code on a accès à Claude codex,.. ). Chacun aura ses préférences mais tu peux donner des recommandations. Il faut au moins 1 ou 2 fallback en cas de problèmes de weekly limits etc par ex »

Destination: next batch (3-ready).

# Grill of the night (2026-12-01, the owner: « Allez on grille les trois et on met dans le batch de cette nuit »). Destination: running batch batch-33.

## Answer 2, configure-Q1: fallback (the owner)

« Bascule automatique ». On a limit reached (a weekly limit and the like), the session passes by itself to the next model of the ordered list the user wrote (one or two fallbacks), and tells the user afterwards. This changes today's rule "No fallback" (`AGENTS.md`, floor 3): the CR rewrites it to allow exactly this, the user's own ordered list and nothing else (no look-alike chosen by chantier).

## Answer 3, configure-Q2: where kept (the owner)

« Par projet, comme aujourd'hui »: the project's configuration file (the one the board's Configuration page already writes). The context size of the Drivers stays a CR apart.

## Answer 4, configure-Q3: the return (the owner)

« Au prochain démarrage d'agent (Recommended) »: agents already running stay on the fallback until they end; an agent started afterwards takes the preferred model again, and switches again if the limit still holds.

## Answer 5, configure-Q4: what the command sets (the owner)

« Modèles, secours, contexte (Recommended) »: each role's model, the fallback list, the context size when the project's configuration carries it; with recommendations by what the host offers. Not the batch limits.

## Answer 6, configure-Q5: reach (the owner)

« Tous les rôles (Recommended) »: every role of a batch (Foreman, Drivers, coders, inspectors...) switches on the project's list when its model is refused for a limit.

## Answer 7, the web page (the owner, with the presentation grill)

« Y mettre les nouveaux réglages (Recommended) »: the Configuration page of the web UI also shows and edits the fallbacks (ordered list) and the context size, so the command and the page write the same file. This belongs to this CR.

## Grilled enough (the owner, 2026-12-01)

Restated in full in chat, « Oui, grillé ». Destination: running batch batch-33.

## Defaults for the night (2026-12-01, the Chief of Staff, on the owner's word « Stop les questions » for the specification)

An open point takes the cautious default, noted in the spec as taken for the owner. A card sentence only where an old one becomes false; an AGENTS.md or floor edit only where a rule becomes false; tests parametrized in existing files; a cause or lead that stays unfound after a time-boxed look is said in Known gaps and the rest ships. No session id or private data in a public item. The release CR-524 stays above this CR.
order: after CR-536 (it edits AGENTS.md, floor.md, the config page and the cards the stack rewrites)

# Answers to the writer's seven questions (2026-12-01, the Chief of Staff, cautious defaults for the owner, who wants the switch to work overnight)

1. One list per project and host; no list per role.
2. The list is read at each agent start, so a list added mid-batch applies to later starts (the owner's answer 4: "an agent started afterwards takes the preferred model again, and switches again if the limit still holds"). Running agents are not touched.
3. The check accepts one or more models, no exact count (the owner: "au moins 1 ou 2"); the interview recommends one or two.
4. Yes: the user's own sessions (Chief of Staff, Griller, board's Griller) never switch; on a limit refusal the Chief of Staff says the exact refusal and names the list's first entry, one sentence.
5. Ship first, the context question dormant: it adds no context key.
6. A switch is made only when the refusal's exact text names a limit (quota, usage, rate); any other refusal is reported with its exact text and never switched (floor 9). A mistaken switch on a limit text is accepted; no ask before the first switch (it would stop the night).
7. No shared CLI write path; the command edits the project's file after the user's yes, the page writes by its existing configuration op.

A spec-critic checks this spec (it rewrites floor 3), then the Chief of Staff applies its fixes and joins it `after CR-536`.

# Answers to the spec-critic's findings (2026-12-01, the Chief of Staff, the critic's recommended options, for the owner)

1. The `fallback` list is read live at each agent start, not frozen at `open`; running agents are untouched (answer 2 of the writer's questions stands). The "frozen with the batch" and "applies at the next batch" wording is removed for this key. The section of open questions is dropped: all seven are settled in this file.
2. Answer 4 is added: on a limit refusal of the user's own session (Chief of Staff), the Chief of Staff says the exact refusal and names the list's first entry, one sentence (in section 3 and in its card edits).
3. The Foreman: on a limit that ends the Foreman's turn, the Chief of Staff restarts the Foreman on the list's next model and tells the user afterwards (answers 2 and 6 of the owner: every role). The three `start-foreman` host rows carry the model by the host's means; a host whose start cannot take a model keeps the old report and says so in Known gaps (marked untested).
4. Names: every `-pN` card or topic name the spec quotes is read again at the base, where CR-518 and CR-519 have joined pages into one page per theme, and replaced by its theme page. The CR stays `after CR-536`, whose real reason is that CR-536 sits after CR-521 and so after the page rewrites.
5. One line in the spec: after this rule rewrite, CR-537's wording on "no fallback" is read again; its "unknown with its cause" still holds.
6. A stop with no readable limit text stays a plain `host failure` with the old report; this is stated in section 3.
7. Bundle: three CRs, the critic's recommendation. THIS CR keeps part (a): the `hosts.<host>.fallback` key, its check, the `fallback:` print, the switch rule in the cards, the host rows (Foreman restart included), the rewrite of floor 3, `AGENTS.md`, `CONTRIBUTING.md`, `docs/agents-and-models.md`, row A10 and `concepts.md`. Part (b), the `/chantier:configure` skill and card with their five-skill ripple, and part (c), the web Configuration page, become two CRs filed from this one, each `after` this CR. The copy of the first specification, before the split, is `work/spec-v1-before-split.md` (for the writers of (b) and (c)).
