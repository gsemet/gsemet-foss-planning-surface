# The board and the web UI do not depend on the orchestration topology

The user's request (2026-12-27), verbatim: "Dans une second CR que tu mettras en P1 pour le prochaine batch, je veux que l’on sépare la partie orchestration de la partie reporting, en gros le board et la web ui doit être indépendant de la topologie (chief of staff, director,…) seule les tâches comptes."

Wanted: separate orchestration from reporting. The Board and the web UI know nothing of which roles exist or how they are stacked (Chief of Staff, Director...); only the tasks count.

P1, for the next batch. Related: [surface-chief-of-staff](../surface-chief-of-staff/01-intent.md), which renames and adds roles; its diagram associates the new Chief of Staff with the multi-project board page. Not grilled.
