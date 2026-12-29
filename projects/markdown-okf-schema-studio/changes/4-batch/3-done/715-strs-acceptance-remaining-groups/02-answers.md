# Answers

- 2026-11-26, the owner, on the three paths CR-505 cannot accept: "Écrire les tests (Recommandé)" (another kind of test, in the follow-up before the switch; strict rule unchanged).
- 2026-11-26, the owner, batch09-Q1: "A. Suite au batch suivant (Recommandé)" (batch-09 keeps the 3 open changes, the 4 anomalies and the release; these follow-ups go to the batch after it, opened after batch-09 closes on the owner's word). This replaces the earlier "Dans batch-09", given before the release rule was said.

- 2026-11-27, owner, asked whether to put this item in P1: « Oui, en P1 ».
- 2026-11-27, the owner, widening this item after reading the requirements site: « mon but est que github pages affiche pour tous les StRS tested by et accepted by. » (the goal is that GitHub Pages shows, for every StRS, both "Tested by" and "Accepted by"). The item therefore also covers the walks on the simulated bench, not the acceptance walks alone.

Facts read at `origin/main` `b9b29c5a` (2026-11-27), not decisions:

- 95 live StRS declare 156 paths. 6 have a simulated walk ("Tested by"), 22 an acceptance ("Accepted by"), none has both: 150 simulated walks and 134 acceptances are missing.
- `requirements/guidelines/project.guidelines.md`, "Benches": a `@tests_req` StRS marker may not sit under `test/integration/`; CORE-007, CORE-008 and TRUST-014 are accepted outside VS Code.
- The simulated walks run on every pull request; the real VS Code jobs run on every push to `main` and on a heavy dispatch.

Open points for the grill:

- Whether "every StRS" means every declared path (as the site shows them), and what the three StRS accepted outside VS Code, and the paths TRUST-012 S1 and S2, show under "Tested by".
- What check keeps both columns filled: the stricter okfreq mode named in `docs/how-we-test.md` asks for acceptance of every path, and it says nothing of simulated walks.
- Whether the acceptance job, or the integration job too, runs on every pull request (asked on 2026-11-27, not answered; last `main` run: acceptance 1.4 min, integration 17.7 min).
- 2026-11-27, the owner, asking about reuse: « on ne peut pas remplacer des tests existant par ces tests ? il y a beaucoup de test d'integration. »

Facts for that question (2026-11-27, not decisions):

- 95 live StRS: 38 declare 1 path, 54 declare 2, 2 declare 3, 1 declares 4 (156 paths).
- CR-504's final marker sort (its `evidence/strs-marker-sort.md`) removed 111 StRS marker lines as "partial path" on live StRS: 65 under `test/integration/`, 46 elsewhere, on 73 StRS; the files named still exist at `b9b29c5a`. Of the 68 StRS with no walk today, 59 have at least one such partial test, 9 have none. The sort is per StRS, not per path, and read only tests that carried a StRS marker then.
- The same sort's rule: every step through the product mechanism, every named state and outcome asserted; an injected page message, a test hook or a faked host result does not count. The simulated bench of `test/visual` plays against a mock host.

Open points for the grill:

- Existing tests first: extend or merge partial tests into whole walks, their SwRS markers kept, before writing new ones.
- How a path that goes through the host can count under "Tested by": a simulated bench running the real host logic, or another rule for that column.
- 2026-11-27, the owner, asked whether both columns are filled for every path (156) or once per StRS (95): « Chaque parcours ». Every declared path of every live StRS shows a "Tested by" and an "Accepted by"; this settles the first open point on "every StRS".
- 2026-11-27, the owner, on what cannot be tested: « pour les req qui sont pas testable il y a un systeme de waiver ».

Facts for that point (`origin/main` `b9b29c5a`, 2026-11-27, not decisions):

- The waiver is `acceptance_exemption: true` with a non-blank `acceptance_exemption_reason`, on a whole StRS (`requirements/tiers/_schema/strs.schema.yaml`); the owner's agreement is needed, and being slow or expensive is not a reason (`.agents/skills/okfreq/references/operations.md`). No StRS carries it today.
- The site shows "waived" and the reason in place of "Accepted by"; "Tested by" still shows its files or its count (`test/site/requirementsViewer/pages.ts`, SwRS-MDOKFSTUDIO-CORE-080 S4).
- CR-505 (Q32, D15): a waiver is only for a StRS with no step that can be automated, with no candidate then. The owner's answer of 2026-11-26 above asks for tests, not a waiver, on the three paths CR-505 could not accept.
- 2026-11-27, the owner, asked whether the waiver of a StRS that cannot be tested also covers "Tested by": « Oui, les deux ». A waived StRS shows "waived" and the reason under both "Tested by" and "Accepted by"; the site shows it under "Accepted by" only today, so the viewer and SwRS-MDOKFSTUDIO-CORE-080 S4 change.

## Grill of 2026-12-25

Short name: `strs-acceptance`

Facts at `origin/main` `ab2b3c5a`: 108 live StRS, 184 paths; 177 lack a "Tested by", 150 lack an "Accepted by", 143 lack both. No StRS carries a waiver. The requirements are now grouped in 13 product scopes, which no longer match the 16 e2e groups.

1. strs-acceptance-Q1: **One change per product scope** (the site's areas), not per e2e group. Replaces the 2026-11-26 "one change per e2e group".
2. strs-acceptance-Q2: for a path that goes through the host, **"Tested by" comes from the simulated bench running the real host logic in memory** (as the embedded web Studio does), not a mock host.
3. strs-acceptance-Q3: **Existing tests first**: complete or merge partial tests into whole walks; new tests only for the gaps.
4. strs-acceptance-Q4: **CI unchanged**: acceptance and integration run on pushes to `main` and on demand.
5. strs-acceptance-Q5: **Strict mode plus a check of our own on "Tested by"**: the last change switches the coverage mode and adds a check refusing a path with no "Tested by".
6. strs-acceptance-Q6: the waiver shown under both columns is fixed **in the first change**; every proposed waiver goes back to the owner, one by one.
7. strs-acceptance-Q7: **All changes go to the next batch**, none to batch-16 (replaces the batch-16 mark of 2026-12-25).
8. strs-acceptance-Q8: the user answered in free text "Batch actuel avec spec".
9. strs-acceptance-Q9 (asked because Q8 contradicted Q7): **All 14 changes join the running batch batch-16, with specifications written now.** Replaces Q7.

The split: one change per product scope (13, `embed` included: it has no "Tested by" at all), filed as `strs-walks-<scope>`, and this item as the last one (coverage-mode switch and the "Tested by" check), after the 13. Griller's choice: `strs-walks-trust` goes first (small, host-heavy, acceptance already partly done); it builds what the others share (the simulated bench on the real host logic, the waiver under both columns), so the other 12 wait for it.

Destination: running batch batch-16.
Spec critic: no (tests and a requirements check).

- 2026-12-25, the owner, walks-trust-Q1: the waiver under both columns shows with the coverage-mode switch, so **in this last change** (replaces strs-acceptance-Q6's "in the first change"); okf-schema draws the pages and ignores waivers in the present mode.
- 2026-12-25, the owner, walks-trust-Q2 and Q3: one test may carry both markers when the product is the built VSIX; TRUST-005 S2 takes its "Tested by" from a test reading the packaged VSIX, an exception limited to that path.

Rules of the whole series (2026-12-26):
- The owner, walks-workspace-Q2: a walk may run over a **simulated VS Code window** (an in-memory `vscode` module around the real host code of the Studio), which `strs-walks-workspace` builds as `test/walks/vscodeWindow.ts`. Only VS Code is simulated; the acceptance walks the path in real VS Code.
- Settled by the Griller: the walks of the series run by a script of their own, `test:walks`, in the visual job `visual-3` (the shortest, 275 s), not in `test:breakout` of `visual`. No job is added. Past three quarters of its limit, the walks are spread over the visual jobs.
- Settled by the Griller: an act the writer makes outside the page (a file chosen in the system dialog, an undo in the text editor) and a state set before the walk (a missing engine file on a throwaway copy) are simulated inputs, within the strict marker rule; the acceptance makes them for real.

- 2026-12-26 (Griller), for the specification of this last change: the split is now 13 `strs-walks-<scope>` and `strs-scenarios-editing` (the owner, walks-editing-Q2); `depends.json` names the 14. Their specifications are in `1-inbox/` or `4-batch/`: read their "Out of scope" and the exceptions the owner agreed to (walks-trust-Q2 and Q3, walks-delivery-Q1 to Q3, walks-workspace-Q1 and Q2, walks-review-Q2), which the check on "Tested by" must accept as they are marked. No use case has a waiver planned.

## Questions of the specification (Griller, 2026-12-26)

- strs-acceptance-Q10: a gap that comes from outside the series (a path or a scenario another change of batch-16 adds with no test) is **filled by this change**, by the rules of the series; it stops if a new use case walk is needed.
- strs-acceptance-Q11: the waiver under "Tested by" is drawn **in this project's site code** (`test/site/requirementsSite/frame.ts`), not in okf-schema.
- The check refuses a path with no "Tested by" or no "Accepted by", a scenario with no test and a live use case with no declared path: the strict mode alone only warns. This is what strs-acceptance-Q5 asks ("strict mode plus a check of our own"). Told to the owner on 2026-12-26.
