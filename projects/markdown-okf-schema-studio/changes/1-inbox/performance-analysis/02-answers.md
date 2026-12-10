Short name: `perf`

# Answers

## Related items found before filing (2026-12-10)

No existing CR asks for a performance analysis. Related items:

- Backlog P2 `edit-mode-restyle-after-a-live-update`: edit mode restyles thousands of elements on a live update.
- Backlog P3 `toolbar-float-has-rule-slows-huge-pages`: document-wide `:has()` selectors slow the load of very large pages.
- Backlog P4 `deep-analysis-review`: review of 2026-10-08 with PERF-01 to PERF-17; partly delivered since (archive 135 and others), so its findings need re-checking.
- Delivered: archives 051 (no webview reload), 135, 420 and 423 (edit mode on large documents), 516 and 517 (comments), 518, 519 and 558 (performance KPIs: CI job, public page, `just perf-kpi`).
- Today's KPIs cover two paths only: `comment-selection` and `comment-create` (SwRS-MDOKFSTUDIO-REVIEW-231).

## Grill, 2026-12-10

1. perf-Q1: **Motive.** "A et C": a measured baseline of the main journeys with no precise symptom, and memory/CPU consumption over a long session.
2. perf-Q2: **Deliverable.** A report with figures, then one CR per retained problem, filed in the inbox. Nothing is fixed in this CR.
3. perf-Q3: **Journeys.** Free answer, verbatim: "Lecture annotetion édition sur des documents très compliqués" (reading, annotation and editing on very complex documents).
4. perf-Q4: **Documents.** Answered "generated + real", then replaced by perf-Q6.
5. perf-Q5: **What makes a document complex.** All four: many diagrams, nested blocks (admonitions, grids, tabs, tables, include), sheer length, many saved comments.
6. perf-Q6: **Real documents.** "Aucun": none. A generator that follows the shape of complex documents is enough.
7. perf-Q7: **Memory and CPU.** "A et B avec mémoire et cpu": a full work session (several previews, edits, comments, then rest) and CPU while typing; both memory and CPU are measured.
8. perf-Q8: **Machine.** The owner's Windows PC, in real VS Code windows; Linux CI is a reference for what it already measures.
9. perf-Q9: **What counts as a problem.** Felt-latency thresholds: a gesture (typing, selection, click) over 100 ms; committing an edit or creating a comment over 500 ms; opening over 2 s; memory that grows and does not come back; CPU used at rest. The KPIs already set in CI keep their maximum.
10. perf-Q10: **Measurement tools.** Kept in the repository: the generator of complex documents and a manual command that replays the campaign. No new blocking threshold in CI.
11. perf-Q11: **Report location.** In the repository under `docs/`, reviewed by a pull request, dated, not published on the site.
12. perf-Q12: **Performance items already in the backlog.** They stay as they are. The report puts figures on them, re-checks the performance findings of the October review, and proposes for each to keep, close or raise it. No duplicate CR.
13. perf-Q13: **Enough grilled?** Free answer, verbatim: "pour moi il faut qu l'on revoit plus ensemble COMMENT tu vas tester les perfs et lancer la CR d'exploration maintenant, dans le batch. attention d'utiliser le nouveau role (donc pas un worker)". So: the measurement method is grilled further; the CR then goes to the running batch; it is run by the new study role (a study CR, `kind: study`), not by a worker.
14. Owner message, same day, verbatim: "rebase toi sur le code qui a evoluer en main et capture bien le sha1 pour ton rapport." The report names the exact commit measured. `main` is at `2a9a2de780ea74d7d439bf1f78394e45b49f9dd3` at the time of the grill (5 commits after `3701e616`).

Destination: running batch batch-14.
